# VoiceGuard — voice provenance

Portable metadata for recorded, enrolled, synthetic and cloned voice sources: source fingerprints, evidence references, rights basis, revocation and declared purpose.

## Quick start

```sh
git clone https://github.com/rrglab/voiceguard.git
cd voiceguard
python3 -m venv .venv
. .venv/bin/activate
python -m pip install pytest
python -m pytest -q
python examples/demo.py
```

Python 3.11+. No runtime dependencies. This extract handles metadata only. It does not authenticate a speaker, verify consent, synthesize audio, store recordings or authorize use. The readiness check only checks presence of declared fields. No biometric models or private voice data are included.

AI agents: start with [AGENTS.md](AGENTS.md). MIT.
