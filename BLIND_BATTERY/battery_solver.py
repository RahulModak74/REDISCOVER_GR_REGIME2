"""PyBaMM ageing solver for the blind battery case (open-source solver; the hidden truth and
the training data both come from here, never from MW* priors).

Cell: OKane2022 parameter set (LG M50-type NMC811/graphite-SiOx, 5 Ah), SPMe model with
SEI growth (solvent-diffusion limited) and irreversible lithium plating.
Hidden mechanism strengths (the two dials):
  sei = log10 SEI solvent diffusivity [m2/s]        in [-20.6, -18.6]
  pl  = log10 plating kinetic rate constant [m/s]   in [-12.0, -10.0]
"""
import numpy as np, pybamm
pybamm.set_logging_level("ERROR")
BOX = {"sei": (-20.6, -18.6), "pl": (-12.0, -10.0)}
N_CYC = 50
CHECK = list(range(5, N_CYC + 1, 5))          # capacity read every 5 cycles
NOISE_PCT = 0.15                               # capacity test precision, % of initial capacity
# name: (ambient degC, charge C-rate, cycles, plain-language label)
CONDITIONS = {
    "first_weeks": (25, 1.0, 50, "25 °C, 1C charge: the ordinary first-weeks test"),
    "hot":         (45, 0.5, 50, "45 °C, gentle C/2 charge"),
    "cold":        (5, 1.0, 50, "5 °C, 1C charge"),
    "longer":      (25, 1.0, 150, "keep the first-weeks test running to 150 cycles"),
}

def simulate(sei, pl, cond):
    T, cr, n, _ = CONDITIONS[cond]
    model = pybamm.lithium_ion.SPMe({"SEI": "solvent-diffusion limited", "lithium plating": "irreversible"})
    pv = pybamm.ParameterValues("OKane2022")
    pv["SEI solvent diffusivity [m2.s-1]"] = 10.0 ** sei
    pv["Lithium plating kinetic rate constant [m.s-1]"] = 10.0 ** pl
    pv["Ambient temperature [K]"] = 273.15 + T
    pv["Initial temperature [K]"] = 273.15 + T
    exp = pybamm.Experiment([(f"Charge at {cr}C until 4.2 V", "Hold at 4.2 V until C/20",
                              "Discharge at 0.5C until 2.5 V")] * n)
    sol = pybamm.Simulation(model, parameter_values=pv, experiment=exp).solve()
    cap = []
    for c in sol.cycles:
        if c is None:
            break
        d = c.steps[-1]["Discharge capacity [A.h]"].entries
        cap.append(d[-1] - d[0])
    if len(cap) < n:
        raise RuntimeError(f"stopped after {len(cap)} cycles")
    cap = np.array(cap)
    fade = 100 * (1 - cap / cap[0])                        # % fade vs cycle 1
    checks = list(range(5, n + 1, 5))
    lli_sei = float(sol["Loss of lithium to negative SEI [mol]"].entries[-1])
    lli_pl = float(sol["Loss of lithium to negative lithium plating [mol]"].entries[-1])
    return {"cycles": checks, "fade_pct": [float(fade[i - 1]) for i in checks],
            "plating_share": lli_pl / max(lli_sei + lli_pl, 1e-30)}
