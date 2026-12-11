"""Open the sealed envelope: check its fingerprint, then compare with what MW* said."""
import json, hashlib
blob = open("sealed/hidden_truth.json", "rb").read()
fp = hashlib.sha256(blob).hexdigest(); pub = open("data/SEAL_SHA256.txt").read().strip()
truth = json.loads(blob); R = json.load(open("results.json"))
from battery_solver import simulate
share = 100 * simulate(truth["sei"], truth["pl"], "first_weeks")["plating_share"]
def inside(v, q): return q[0] <= v <= q[2]
rev = {"fingerprint_matches": fp == pub, "truth": {"sei": truth["sei"], "pl": truth["pl"], "plating_share_pct": round(share, 1)},
       "family_contained_truth": {"sei": inside(truth["sei"], R["family"]["sei"]), "pl": inside(truth["pl"], R["family"]["pl"])},
       "after_test_contains_truth": {"sei": inside(truth["sei"], R["after_test"]["sei"]), "pl": inside(truth["pl"], R["after_test"]["pl"]),
                                     "plating_share": inside(share, R["after_test"]["plating_share_pct"])}}
R["reveal"] = rev; json.dump(R, open("results.json", "w"), indent=1)
print(json.dumps(rev, indent=1))
