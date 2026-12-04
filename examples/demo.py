from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from voice_provenance import VoiceProvenanceArtifact, VoiceSourceType
a = VoiceProvenanceArtifact("example","synthetic-subject",VoiceSourceType.SYNTHETIC)
assert a.advisory_gate()[0] is False
print(a.advisory_gate())
