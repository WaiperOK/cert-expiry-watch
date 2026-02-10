# tls-expiry-report

Small CLI to report TLS certificate expiry dates for hosts.

## Install (dev)

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
```

## Usage

```bash
tls-expiry-report --help
```

## Tests

```bash
python -m unittest discover -s tests
```

## Notes

- This tool uses an unverified TLS context so it can read certificate dates even for self-signed certs.
- Always validate certificates properly in production code.
