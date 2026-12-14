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

AI agents: start with [AGENTS.md](AGENTS.md). [RSAL 1.0](LICENSE), source-available.

## Licensing (prospective)
[RSAL 1.0](LICENSE): up to two commercial human users free; from the third a commercial license is required. AI agents do not count. Prior MIT grants remain valid. [Paid subscriptions](https://github.com/rrglab/rrglab/blob/main/COMMERCIAL-SUBSCRIPTION-POLICY.txt).
