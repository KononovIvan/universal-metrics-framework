"""Rebuild upstream NDJSON exactly; does not transmit data."""
from pathlib import Path
import hashlib
root = Path(__file__).resolve().parent
parts = sorted((root / "dataset-parts").glob("part-*"))
assert len(parts) == 8
payload = b"".join(p.read_bytes() for p in parts)
assert len(payload) == 9443687, len(payload)
sha = hashlib.sha1(b"blob " + str(len(payload)).encode() + b"\0" + payload).hexdigest()
assert sha == "b46db8858aaf06c64763448641819bf3a20677a9", sha
out = root / "copilot_adoption_details_response_sample.json"
out.write_bytes(payload)
print(out, sha)
