# cert-expiry-watch

Certificate expiry monitoring CLI for infra and SRE workflows.

## Overview

Monitor TLS certificate expiry windows for one or many endpoints.

## Why This Exists

Use it in CI/CD, cron, or incident response to catch soon-to-expire certs before outages.

## Features

- Single-host and batch-host scanning
- Machine-readable JSON output for automation
- Human-readable table output for terminal use
- Error-tolerant behavior across mixed host lists

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .
```

## Quick Start

```bash
cert-expiry-watch example.com github.com
cert-expiry-watch --file hosts.txt --json
```

## Development

```bash
python -m pip install -U pip
python -m pip install -e . ruff build
ruff check src tests
PYTHONPATH=src python -m unittest discover -s tests
python -m build
```

## CI

This repository uses GitHub Actions for linting, test execution, and package build validation on every push and pull request.

## Security Notes

- Treat this repository as a developer utility, not a hosted auth platform.
- Review outputs before making security decisions in production environments.
