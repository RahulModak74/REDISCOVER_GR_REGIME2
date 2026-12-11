"""MW* Regime 2 on a blind battery.
  python3 mw_family.py family          # learn manifold, gates, family from first-weeks data, rank tests
  python3 mw_family.py update <cond>   # add the hidden cell's result on the chosen test
Never reads sealed/. Posterior on an exact 2-D grid over the two dials (flat prior over the box)."""
import json, sys, zlib, numpy as np, torch
from battery_solver import BOX, CONDITIONS, NOISE_PCT
torch.manual_seed(0); np.random.seed(0)
runs = [json.loads(l) for l in open("data/solver_runs.jsonl")]
ok = [r for r in runs if r["ok"]]
OUT = json.load(open("results.json")) if len(sys.argv) > 1 and sys.argv[1] == "update" else {}
OUT["solver_runs_ok"] = len(ok); OUT["solver_runs_failed"] = len(runs) - len(ok)

def norm(sei, pl):
    return np.c_[(np.asarray(sei) - np.mean(BOX["sei"])) / 1.0, (np.asarray(pl) - np.mean(BOX["pl"])) / 1.0]

# ---------------- the manifold: one smooth surrogate per test condition ----------------
NETS, GATE = {}, {}
for cond in CONDITIONS:
    rs = [r for r in ok if r["cond"] == cond and r["tag"].startswith("train_")]
    X = torch.tensor(norm([r["sei"] for r in rs], [r["pl"] for r in rs]), dtype=torch.float32)
    Y = torch.tensor([r["fade_pct"] + [100 * r["plating_share"]] for r in rs], dtype=torch.float32)
    idx = torch.randperm(len(rs)); ntr = int(0.8 * len(rs)); tr, te = idx[:ntr], idx[ntr:]
    mu, sd = Y[tr].mean(0), Y[tr].std(0) + 1e-6
    net = torch.nn.Sequential(torch.nn.Linear(2, 96), torch.nn.SiLU(), torch.nn.Linear(96, 96), torch.nn.SiLU(),
                              torch.nn.Linear(96, Y.shape[1]))
    opt = torch.optim.Adam(net.parameters(), 3e-3)
    for it in range(8000):
        opt.zero_grad(); l = (((net(X[tr]) - (Y[tr] - mu) / sd)) ** 2).mean(); l.backward(); opt.step()
        if it in (5000, 7000):
            for g in opt.param_groups: g["lr"] /= 4
    with torch.no_grad():
        P = net(X[te]) * sd + mu
    err = (P[:, :-1] - Y[te, :-1]).abs()
    GATE[cond] = {"n_train": ntr, "n_test": len(te), "fade_max_abs_err": round(float(err.max()), 3),
                  "fade_rms_err": round(float(err.pow(2).mean().sqrt()), 3),
                  "plating_share_rms_err_pct": round(float((P[:, -1] - Y[te, -1]).pow(2).mean().sqrt()), 2)}
    NETS[cond] = (net, mu, sd)
OUT["manifold_gate"] = GATE
print("[manifold]", json.dumps(GATE))

G = 241
gs, gp = np.meshgrid(np.linspace(*BOX["sei"], G), np.linspace(*BOX["pl"], G), indexing="ij")
XG = torch.tensor(norm(gs.ravel(), gp.ravel()), dtype=torch.float32)
PRED = {}
with torch.no_grad():
    for cond, (net, mu, sd) in NETS.items():
        PRED[cond] = (net(XG) * sd + mu).numpy()            # (G*G, n_checks + 1)

def loglik(cond, meas):
    return -0.5 * (((PRED[cond][:, :-1] - np.asarray(meas)) / NOISE_PCT) ** 2).sum(1)

def post_from(ll):
    w = np.exp(ll - ll.max()); return w / w.sum()

def hdr_contains(w, i_true, mass=0.95):
    order = np.argsort(w)[::-1]; c = np.cumsum(w[order]); thr = w[order][np.searchsorted(c, mass)]
    return bool(w[i_true] >= thr)

def summarize(w):
    def q(v):
        o = np.argsort(v); c = np.cumsum(w[o]); return [round(float(v[o][np.searchsorted(c, p)]), 3) for p in (0.025, 0.5, 0.975)]
    s, p = gs.ravel(), gp.ravel()
    ms, mp = (w * s).sum(), (w * p).sum()
    corr = ((w * (s - ms) * (p - mp)).sum()) / np.sqrt((w * (s - ms) ** 2).sum() * (w * (p - mp) ** 2).sum())
    return {"sei": q(s), "pl": q(p), "corr": round(float(corr), 3),
            "plating_share_pct": q(PRED["first_weeks"][:, -1]),
            "fade_at_150_cycles_pct": q(PRED["longer"][:, -2])}

def predictive(w, cond):
    v = PRED[cond][:, -2]                         # fade at the end of the test
    o = np.argsort(v); c = np.cumsum(w[o])
    lo, med, hi = (float(v[o][np.searchsorted(c, p)]) for p in (0.025, 0.5, 0.975))
    return {"end_fade_pct": [round(lo, 2), round(med, 2), round(hi, 2)], "spread_over_noise": round((hi - lo) / NOISE_PCT, 1)}

if sys.argv[1] == "family":
    # ---- known-truth gates: solver cells never used in training, measured with noise
    gates = {}
    for r in [r for r in ok if r["tag"].startswith("gate_")]:
        if r["cond"] != "first_weeks":
            continue
        rng = np.random.default_rng(zlib.crc32(r["tag"].encode()))
        meas = np.array(r["fade_pct"]) + rng.normal(0, NOISE_PCT, len(r["fade_pct"]))
        w = post_from(loglik("first_weeks", meas))
        i = np.argmin((gs.ravel() - r["sei"]) ** 2 + (gp.ravel() - r["pl"]) ** 2)
        inside = hdr_contains(w, i)
        # then the best test for that cell, from solver truth, and the collapse
        best = max((c for c in CONDITIONS if c != "first_weeks"), key=lambda c: predictive(w, c)["spread_over_noise"])
        rt = next(x for x in ok if x["tag"] == r["tag"] and x["cond"] == best)
        meas2 = np.array(rt["fade_pct"]) + rng.normal(0, NOISE_PCT, len(rt["fade_pct"]))
        w2 = post_from(loglik("first_weeks", meas) + loglik(best, meas2))
        gates[r["tag"]] = {"truth": [r["sei"], r["pl"]], "true_plating_share_pct": round(100 * r["plating_share"], 1),
                           "family_contains_truth": inside, "best_test": best, "after_test_contains_truth": hdr_contains(w2, i),
                           "after_test": summarize(w2)}
        print("[gate]", r["tag"], gates[r["tag"]]["family_contains_truth"], best, gates[r["tag"]]["after_test_contains_truth"])
    OUT["known_truth_gates"] = gates
    # ---- the blind cell
    fw = json.load(open("data/first_weeks.json"))
    ll0 = loglik("first_weeks", fw["fade_pct"]); w0 = post_from(ll0)
    OUT["family"] = summarize(w0)
    OUT["candidate_tests"] = {c: {"label": CONDITIONS[c][3], **predictive(w0, c)} for c in CONDITIONS if c != "first_weeks"}
    OUT["chosen_test"] = max(OUT["candidate_tests"], key=lambda c: OUT["candidate_tests"][c]["spread_over_noise"])
    np.save("data/post_family.npy", w0.reshape(G, G))
    print("[family]", json.dumps(OUT["family"]))
    print("[tests]", json.dumps(OUT["candidate_tests"]))
    print("[chosen]", OUT["chosen_test"])
else:
    cond = sys.argv[2]
    fw = json.load(open("data/first_weeks.json")); tt = json.load(open(f"data/test_{cond}.json"))
    w1 = post_from(loglik("first_weeks", fw["fade_pct"]) + loglik(cond, tt["fade_pct"]))
    OUT["after_test"] = {"test": cond, **summarize(w1)}
    np.save("data/post_after.npy", w1.reshape(G, G))
    print("[after]", json.dumps(OUT["after_test"]))
json.dump(OUT, open("results.json", "w"), indent=1)
