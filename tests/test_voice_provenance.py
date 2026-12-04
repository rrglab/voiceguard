from dataclasses import fields

from voice_provenance import VoiceProvenanceArtifact, VoiceSourceType


def _clone(**overrides):
    values = {
        "artifact_id": "voice-1",
        "subject_ref": "person:123",
        "source_type": VoiceSourceType.CLONED,
        "source_hashes": ("sha256:source-a",),
        "provenance_refs": ("evidence:enrollment-1",),
        "rights_basis_refs": ("consent:voice-clone-1",),
        "purpose_scope": ("assistant-voice",),
        "producer": "pocket-tts-adapter",
        "model_id": "pocket-tts",
    }
    values.update(overrides)
    return VoiceProvenanceArtifact(**values)


def test_complete_clone_provenance_is_advisory_ready():
    allowed, reason = _clone().advisory_gate()
    assert allowed is True
    assert reason == "advisory evidence ready"


def test_missing_rights_basis_fails_closed():
    allowed, reason = _clone(rights_basis_refs=()).advisory_gate()
    assert allowed is False
    assert "consent or mandate" in reason


def test_revoked_provenance_fails_closed():
    allowed, reason = _clone(revoked=True).advisory_gate()
    assert allowed is False
    assert "revoked" in reason


def test_clone_requires_synthesis_provenance():
    assert _clone(model_id=None).advisory_gate()[0] is False
    assert _clone(producer="").advisory_gate()[0] is False


def test_fingerprint_changes_when_source_changes():
    a = _clone(source_hashes=("sha256:a",))
    b = _clone(source_hashes=("sha256:b",))
    assert a.evidence_fingerprint() != b.evidence_fingerprint()
    assert len(a.evidence_fingerprint()) == 64


def test_artifact_has_no_raw_audio_field():
    names = {f.name for f in fields(VoiceProvenanceArtifact)}
    assert "audio" not in names
    assert "voice_sample" not in names
