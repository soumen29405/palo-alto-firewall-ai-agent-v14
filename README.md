# Palo Alto Firewall AI Agent V14
## Secure MCP-Based Firewall Tool Integration — Mock Prototype

Local stdio MCP server exposing exactly two read-only tools over synthetic policy data.
This is a tool server for an external agent host, not an autonomous agent or live firewall connector.

```text
External MCP host -> stdio MCP server -> allowlisted tools
                                      -> synthetic policy records
                                      -> host receives result
```

## Run
Python 3.11+. Install a reviewed MCP SDK release in an isolated environment:
```bash
python -m venv .venv
python -m pip install -r requirements.txt
python server.py
```
Use a compatible MCP client or Inspector to call `list_rules` and `get_rule`.
Run `python -m unittest discover -s tests -v` for offline policy tests.

## Boundaries
No PAN-OS/Panorama connection, credentials, network transport, authentication, audit trail, authorization per user, writes, LLM, or autonomous execution. Stdio access relies on the local host's process permissions; this is not an authenticated enterprise service. Exact-name validation limits lookup inputs. Synthetic results only. SDK integration and MCP client interoperability have not been tested in this package. Not production-ready.
