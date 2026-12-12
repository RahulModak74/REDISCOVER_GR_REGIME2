"""Published bounds used by the family map. Every number here is copied from the cited paper; nothing is fitted.
E_Pl = M_Pl = 1.22e19 GeV (the convention of both LHAASO and IceCube papers below)."""
E_PL_GEV = 1.22e19
Z95, Z90 = 1.6449, 1.2816          # one-sided Gaussian quantiles used to turn a limit into a width

BOUNDS = {
    # ---------------- gamma-ray bursts ----------------
    "grb_tof_linear": dict(
        what="photon time of flight, linear (n=1) energy dependence",
        limit="E_QG,1 > 10 E_Pl (95% CL)", xi_max=0.1, z=Z95,
        source="LHAASO Collaboration, GRB 221009A, arXiv:2402.06009 (PRL 133, 071501)",
        url="https://arxiv.org/abs/2402.06009"),
    "grb_tof_quadratic": dict(
        what="photon time of flight, quadratic (n=2) energy dependence",
        limit="E_QG,2 > 6e-8 E_Pl (95% CL)", xi_max=1 / 6e-8 ** 2, z=Z95,
        source="LHAASO Collaboration, GRB 221009A, arXiv:2402.06009",
        url="https://arxiv.org/abs/2402.06009"),
    "grb_polarization": dict(
        what="vacuum birefringence (helicity-dependent linear term) from GRB polarization",
        limit="|xi| <= 5.3e-14 (the more conservative of the two values in the arXiv versions; treated as 95%)",
        xi_max=5.3e-14, z=Z95,
        source="F. W. Stecker, GRB 041219a polarization, arXiv:1102.2784",
        url="https://arxiv.org/abs/1102.2784"),
    # ---------------- neutrino oscillations (decoherence) ----------------
    "nu_decoherence": dict(
        what="loss of coherence in atmospheric-neutrino oscillations, Gamma(E) = Gamma0 (E/E0)^n, E0 = 1 TeV",
        limit="90% CL upper limits on Gamma0 (state-selection model), Table 1",
        gamma90_eV={0: 2.36e-15, 1: 4.58e-16, 2: 7.26e-19, 3: 6.05e-21}, E0_GeV=1e3, z=Z90,
        natural="Gamma(E) = E^n / M_Pl^(n-1): 'natural Planck-suppressed decoherence', excluded for 0<=n<=3",
        source="IceCube Collaboration, arXiv:2610.14144 (10.7 yr); earlier Nature Phys. 20, 913 (2024), arXiv:2308.00105",
        url="https://arxiv.org/abs/2610.14144"),
    # ---------------- atomic clocks ----------------
    "clock_noncommutative": dict(
        what="canonical non-commutativity [x^mu, x^nu] = i theta^{mu nu}, from clock-comparison (Cs/Hg) Lorentz tests",
        limit="|theta| < (10 TeV)^-2, i.e. Lambda_NC = 1/sqrt(theta) > 10 TeV", Lambda_min_GeV=1e4, z=Z95,
        source="Lane, arXiv:hep-ph/0201039; Aghababaei & Haghighat, PRD 96, 075017 (2017), arXiv:1710.04402",
        url="https://arxiv.org/abs/1710.04402"),
    "clock_electron_LV": dict(
        what="electron Lorentz-violation coefficients c_jk from two Yb+ optical clocks (state of the art, context only)",
        limit="c_jk ~ 1e-20 (1 sigma), Table 2", source="Sanner et al., Nature 567, 204 (2019), arXiv:1809.10742",
        url="https://arxiv.org/abs/1809.10742"),
}
