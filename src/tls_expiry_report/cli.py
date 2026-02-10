from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone

from .core import fetch_tls_info


def _split_host_port(value: str) -> tuple[str, int]:
    if ":" in value and value.count(":") == 1:
        host, port_s = value.split(":", 1)
        return host, int(port_s)
    return value, 443


def _read_hosts_file(path: str) -> list[str]:
    hosts: list[str] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            raw = line.strip()
            if not raw or raw.startswith("#"):
                continue
            hosts.append(raw)
    return hosts


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="tls-expiry-report")
    p.add_argument("hosts", nargs="*", help="Hosts (optionally host:port)")
    p.add_argument("-f", "--file", help="File with hosts, one per line")
    p.add_argument("--timeout", type=float, default=5.0, help="Timeout in seconds (default: 5)")
    p.add_argument("--json", action="store_true", help="Output JSON")

    ns = p.parse_args(argv)

    targets: list[str] = []
    if ns.file:
        targets.extend(_read_hosts_file(ns.file))
    targets.extend(ns.hosts)

    if not targets:
        p.error("Provide hosts or --file")

    rows = []
    now = datetime.now(timezone.utc)
    for t in targets:
        host, port = _split_host_port(t)
        info = fetch_tls_info(host=host, port=port, timeout_s=ns.timeout)
        days_left = None
        if info.not_after is not None:
            days_left = int((info.not_after - now).total_seconds() // 86400)
        rows.append(
            {
                "host": info.host,
                "port": info.port,
                "not_after": info.not_after.isoformat() if info.not_after else None,
                "days_left": days_left,
                "subject": info.subject,
                "issuer": info.issuer,
                "error": info.error,
            }
        )

    if ns.json:
        json.dump(rows, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0

    header = ["host", "port", "not_after", "days_left", "error"]
    print("\t".join(header))
    for r in rows:
        print("\t".join(str(r.get(k) or "") for k in header))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
