import hashlib, json, os, re
from pathlib import Path

e = os.environ
def verify(receipt):
    expected = e["CENTER_SHA"]
    assert re.fullmatch(r"[0-9a-f]{40}", expected)
    assert receipt["center_repo"] == "deer-flow/merge-queue-playground"
    assert receipt["center_sha"] == expected
    assert receipt["caller_sha"] == e["CALLER_SHA"]
    assert receipt["candidate_sha256"] == hashlib.sha256(Path("poc/candidate.json").read_bytes()).hexdigest()
    assert receipt["attempt"] == int(e["ATTEMPT"])
    assert receipt["publish"] is False
    assert receipt["optional_mismatch"] in {"advisory_failed", "not_applicable"}

receipt = json.loads(Path("channel-receipt.json").read_text())
verify(receipt)
stale = dict(receipt, center_sha="0" * 40)
try:
    verify(stale)
except AssertionError:
    print("Stale shared SHA rejected")
else:
    raise AssertionError("Stale SHA accepted")
print("VERIFIED", json.dumps(receipt))
