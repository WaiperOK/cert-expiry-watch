from __future__ import annotations

import datetime as dt
import socket
import ssl
from dataclasses import dataclass

_CERT_TIME_FMT = "%b %d %H:%M:%S %Y %Z"


def parse_cert_time(value: str) -> dt.datetime:
    """Parse OpenSSL-style GMT timestamp (e.g. 'Jun  1 12:00:00 2026 GMT')."""
    parsed = dt.datetime.strptime(value, _CERT_TIME_FMT)
    return parsed.replace(tzinfo=dt.timezone.utc)


@dataclass(frozen=True)
class TlsInfo:
    host: str
    port: int
    not_after: dt.datetime | None
    subject: str | None
    issuer: str | None
    error: str | None


def fetch_tls_info(host: str, port: int = 443, timeout_s: float = 5.0) -> TlsInfo:
    """Fetch TLS certificate info.

    Note: this uses an unverified TLS context so it can fetch certs even when
    they are self-signed or hostname validation would fail.
    """
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    try:
        with socket.create_connection((host, port), timeout=timeout_s) as sock:
            with context.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert()

        not_after_raw = cert.get("notAfter")
        not_after = parse_cert_time(not_after_raw) if not_after_raw else None

        def _format_name(name) -> str | None:
            if not name:
                return None
            parts: list[str] = []
            for rdn in name:
                for k, v in rdn:
                    parts.append(f"{k}={v}")
            return ", ".join(parts) if parts else None

        return TlsInfo(
            host=host,
            port=port,
            not_after=not_after,
            subject=_format_name(cert.get("subject")),
            issuer=_format_name(cert.get("issuer")),
            error=None,
        )
    except Exception as e:  # noqa: BLE001
        return TlsInfo(
            host=host,
            port=port,
            not_after=None,
            subject=None,
            issuer=None,
            error=str(e),
        )
