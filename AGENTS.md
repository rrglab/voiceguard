# Agent entry point — voiceguard

`voice_provenance.py` defines the voice-provenance metadata model; `examples/demo.py` uses synthetic declarations. Read [README.md](README.md) for project scope.

## Verify locally

Use Python 3.11+ from a clean checkout. Run only the fixture commands below; report the exact revision, results and any skips.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install pytest
python -m pytest -q
python examples/demo.py
```

## Boundaries

A complete metadata record is not authenticated identity, verified consent, or permission to use a recording. Do not include voice samples, biometric models, or real enrollment records.
