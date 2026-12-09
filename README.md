# Jarvondis

Jarvondis is a local-first, multi-skill Python companion. It currently provides a conversational CLI, lightweight task/health/system skills, memory persistence, and a Panther-OS command surface.

## Requirements

- Python 3.10 or newer
- No third-party runtime dependencies are currently required
- `pytest` and `flake8` are development-only dependencies

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python cli/jarvondis_cli.py
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python cli\jarvondis_cli.py
```

## Entry points

- CLI module: `python cli/jarvondis_cli.py`
- Direct orchestrator import:

```python
from jarvondis import Jarvondis

jarvondis = Jarvondis()
print(jarvondis.respond("hello"))
```

## Environment variables

The repository includes `.env.example`. The current implementation does not automatically load `.env`; copy values into the process environment if a future wrapper or host uses them. `Jarvondis(...)` constructor arguments remain the supported direct configuration interface.

| Variable | Default | Purpose |
| --- | --- | --- |
| `JARVONDIS_MEMORY_FILE` | `jarvondis_memory.json` | Default memory location |
| `JARVONDIS_GUARDIAN_MODE` | `companion` | Starting guardian mode |
| `JARVONDIS_CHANNEL` | `captain-log` | Response channel |
| `JARVONDIS_KID_SAFE` | `true` | Enables the lightweight kid-safe text filter |

Memory is stored locally and is not transmitted by the core implementation.

## Panther-OS commands

```text
panther help
panther identity
panther status
panther mode companion
panther memory show
panther clear
```

## Tests

```bash
pytest
flake8 . --select=E9,F63,F7,F82
python cli/jarvondis_cli.py
```

## Current limitations

- Chat and task skills use local placeholder/rule-based logic; no LLM provider is configured.
- ErebusSync is a non-networked interface-compatible placeholder until the real backend contract is available.
- The HTML file is a static interface/preview and is not a separate Python server.
- GitHub Pages, if enabled, serves static repository content and cannot execute the Python CLI.

## Architecture assumptions

The repository was audited as a local-first Python application. Missing data-model and Erebus modules were restored as lightweight modules. The static HTML remains separate from the CLI and future Python web deployment should use a dedicated server entry point rather than Pages if backend behavior is required.
