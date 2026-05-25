# Proxy Pulse Checker

Small async proxy validator for HTTP/SOCKS proxy lists. Built for automation workers that need fresh proxy candidates.

## Features
- Reads plain text proxy lists
- Concurrent health checks
- Latency scoring
- JSON and text output
- Safe default timeout

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python proxy_pulse.py examples/proxies.txt --target https://httpbin.org/ip
```
