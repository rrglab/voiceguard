"""Voice provenance artifact for enrolled, synthetic and cloned voices.

The artifact carries evidence references only. It stores no raw audio and does
not authorize synthesis or execution. REHT remains the authorization boundary.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class VoiceSourceType(str, Enum):
    ENROLLED = "enrolled"
    RECORDED = "recorded"
    SYNTHETIC = "synthetic"
    CLONED = "cloned"


@dataclass(frozen=True)
class VoiceProvenanceArtifact:
    """Governed metadata for a voice identity/synthesis source."""

    artifact_id: str
    subject_ref: str
    source_type: VoiceSourceType
    source_hashes: tuple[str, ...] = field(default_factory=tuple)
    provenance_refs: tuple[str, ...] = field(default_factory=tuple)
    rights_basis_refs: tuple[str, ...] = field(default_factory=tuple)
    purpose_scope: tuple[str, ...] = field(default_factory=tuple)
    producer: str = ""
    model_id: Optional[str] = None
    supersedes: Optional[str] = None
    revoked: bool = False

    def __post_init__(self) -> None:
        if not self.artifact_id or not self.subject_ref:
            raise ValueError("artifact_id and subject_ref are required")

    def evidence_fingerprint(self) -> str:
        payload = {
            "artifact_id": self.artifact_id,
            "subject_ref": self.subject_ref,
            "source_type": self.source_type.value,
            "source_hashes": sorted(self.source_hashes),
            "provenance_refs": sorted(self.provenance_refs),
            "rights_basis_refs": sorted(self.rights_basis_refs),
            "purpose_scope": sorted(self.purpose_scope),
            "producer": self.producer,
            "model_id": self.model_id,
            "supersedes": self.supersedes,
            "revoked": self.revoked,
        }
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return hashlib.sha256(raw).hexdigest()

    def advisory_gate(self) -> tuple[bool, str]:
        """Check evidence completeness without granting authority."""
        if self.revoked:
            return False, "voice provenance revoked"
        if not self.source_hashes:
            return False, "missing source fingerprint"
        if not self.provenance_refs:
            return False, "missing provenance evidence"
        if not self.rights_basis_refs:
            return False, "missing consent or mandate evidence"
        if self.source_type in (VoiceSourceType.SYNTHETIC, VoiceSourceType.CLONED):
            if not self.model_id or not self.producer:
                return False, "missing synthesis provenance"
        return True, "advisory evidence ready"


__all__ = ["VoiceProvenanceArtifact", "VoiceSourceType"]
