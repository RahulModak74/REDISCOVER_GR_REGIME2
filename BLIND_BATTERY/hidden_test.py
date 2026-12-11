"""Run one more test on the HIDDEN cell and publish only the measured data (the answer stays sealed)."""
import json, sys, zlib, numpy as np
from battery_solver import CONDITIONS, NOISE_PCT, simulate
cond = sys.argv[1]
truth = json.load(open("sealed/hidden_truth.json"))
out = simulate(truth["sei"], truth["pl"], cond)
rng = np.random.default_rng([truth["noise_seed"], zlib.crc32(cond.encode())])
meas = [round(f + rng.normal(0, NOISE_PCT), 3) for f in out["fade_pct"]]
json.dump({"condition": cond, "label": CONDITIONS[cond][3], "cycles": out["cycles"], "fade_pct": meas,
           "noise_pct": NOISE_PCT}, open(f"data/test_{cond}.json", "w"), indent=1)
print(f"published data/test_{cond}.json")
