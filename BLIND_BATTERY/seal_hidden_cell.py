"""Step 1 of the blind protocol. Draws a hidden ageing mix from the operating system's random
source, runs the hidden cell through the first-weeks test, publishes only the measured data and
a SHA-256 fingerprint of the sealed answer. Nobody looks inside sealed/ until reveal.py."""
import json, hashlib, secrets, os, numpy as np
from battery_solver import BOX, CONDITIONS, NOISE_PCT, simulate
os.makedirs("sealed", exist_ok=True); os.makedirs("data", exist_ok=True)
if os.path.exists("sealed/hidden_truth.json"):
    raise SystemExit("already sealed")
r = secrets.SystemRandom()
truth = {"sei": round(r.uniform(*BOX["sei"]), 4), "pl": round(r.uniform(*BOX["pl"]), 4),
         "noise_seed": secrets.randbits(32), "salt": secrets.token_hex(16)}
blob = json.dumps(truth, sort_keys=True).encode()
open("sealed/hidden_truth.json", "wb").write(blob)
fp = hashlib.sha256(blob).hexdigest()
open("data/SEAL_SHA256.txt", "w").write(fp + "\n")
out = simulate(truth["sei"], truth["pl"], "first_weeks")
rng = np.random.default_rng(truth["noise_seed"])
meas = [round(f + rng.normal(0, NOISE_PCT), 3) for f in out["fade_pct"]]
json.dump({"condition": "first_weeks", "label": CONDITIONS["first_weeks"][3], "cycles": out["cycles"],
           "fade_pct": meas, "noise_pct": NOISE_PCT}, open("data/first_weeks.json", "w"), indent=1)
print("sealed. SHA-256 of the hidden answer:", fp)
print("published data/first_weeks.json (measured fade only)")
