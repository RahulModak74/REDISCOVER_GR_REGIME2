"""Training data for the MW* manifold: PyBaMM runs over the two dials, for every candidate test.
Also runs 3 known-truth cells (fixed, not in training) for the gates. Output: data/solver_runs.jsonl"""
import json, os, sys, time, numpy as np
from multiprocessing import Pool
from scipy.stats import qmc
from battery_solver import BOX, CONDITIONS, simulate

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
GATES = {"gate_sei_heavy": (-18.9, -11.8), "gate_plating_heavy": (-20.4, -10.3), "gate_mixed": (-19.6, -11.0)}

def job(a):
    tag, sei, pl, cond = a
    t = time.time()
    try:
        out = simulate(sei, pl, cond); ok = True
    except Exception as e:
        out = {"error": repr(e)[:120]}; ok = False
    return {"tag": tag, "sei": sei, "pl": pl, "cond": cond, "ok": ok, "sec": round(time.time() - t, 1), **out}

if __name__ == "__main__":
    pts = qmc.Sobol(2, seed=7).random(N)
    sei = BOX["sei"][0] + pts[:, 0] * (BOX["sei"][1] - BOX["sei"][0])
    pl = BOX["pl"][0] + pts[:, 1] * (BOX["pl"][1] - BOX["pl"][0])
    jobs = [(f"train_{i}", float(sei[i]), float(pl[i]), c) for c in ("longer", "cold", "hot", "first_weeks") for i in range(N)]
    jobs = [(g, s, p, c) for g, (s, p) in GATES.items() for c in CONDITIONS] + jobs
    done = set()
    if os.path.exists("data/solver_runs.jsonl"):
        for l in open("data/solver_runs.jsonl"):
            d = json.loads(l); done.add((d["tag"], d["cond"]))
    jobs = [j for j in jobs if (j[0], j[3]) not in done]
    t0 = time.time()
    with Pool(11, maxtasksperchild=20) as p, open("data/solver_runs.jsonl", "a") as f:
        for k, r in enumerate(p.imap_unordered(job, jobs)):
            f.write(json.dumps(r) + "\n"); f.flush()
            if k % 50 == 0:
                print(f"{k}/{len(jobs)} {time.time()-t0:.0f}s", flush=True)
    print("done", time.time() - t0)
