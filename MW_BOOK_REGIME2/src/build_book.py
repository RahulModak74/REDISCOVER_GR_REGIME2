#!/usr/bin/env python3
"""MW: From Data to Laws -- Regime 2 of the MW framework (companion to Edition 3).
Build:  python3 make_figs.py && python3 build_book.py && python3 render.py $PWD/book.html ../MW_From_Data_to_Laws_Regime2.pdf"""
import json, os, html as H
RUN = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import os
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
def fig(n, cap, w=None):
    st = f' style="max-width:{w}%"' if w else ""
    return f'<div class="fig"><img src="{n}"{st}><div class="c">{cap}</div></div>'
def ban(k, t, sub): return f'<section class="chap"><div class="ban"><div class="k">{k}</div><h1>{t}</h1><i>{sub}</i></div>'
def part(k, t, sub, badge=""): return f'<section class="pt"><div class="k">{k}</div><h1>{t}</h1><p>{sub}</p>{badge}</section>'
def ans(t): return f'<div class="ans"><div class="t">QUICK ANSWER</div>{t}</div>'
def good(h, t): return f'<div class="good"><div class="t">{h}</div>{t}</div>'
def note(h, t): return f'<div class="note"><div class="t">{h}</div>{t}</div>'
def lane(t): return f'<div class="lane"><div class="t">STAYING IN OUR LANE</div>{t}</div>'
def dev(t, code=None):
    c = f"<pre>{code}</pre>" if code else ""
    return f'<div class="dev"><div class="t">FOR DEVELOPERS</div>{t}{c}</div>'
def who(w, why): return f'<p class="who"><b>Who asks:</b> {w}. <b>Why it matters:</b> {why}</p>'
def tbl(head, rows, cls=""):
    h = "<tr>" + "".join(f"<th>{x}</th>" for x in head) + "</tr>" if head else ""
    return f'<table class="{cls}">' + h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"
TITLE = "MW: From Data to Laws · Regime 2"
css = open("style.css").read().replace("Bayesian Geometry vs GPU Clusters · Edition 2", TITLE)
R = json.load(open(f"{RUN}/results.json"))
P, F, HO = R["pre1915"], R["field_eq_family"], R["holdout_updates"]
h1, h2 = list(HO.values())
def rng(v, d=2): return f"{v[1]:.{d}f} [{v[0]:.{d}f}, {v[2]:.{d}f}]"
REPO = "github.com/RahulModak74/MW_REDISCOVER_GR"
FOUND = '<span class="st st-g">RESULT · REPRODUCIBLE</span>'
NEXT = '<span class="st st-a">WHERE WE APPLY IT NEXT</span>'
D5 = dev("Solver: solver.py (perihelion_shift, light_deflection; mpmath, 60 digits, Gauss–Legendre). Pipeline: run_regime2.py, stages A (solver data) and B (surrogate and gate).", 'python3 -c "import solver; print(solver.perihelion_shift(3.92e7, 0.2056, 1, 1))"   # 5.02e-07 rad per orbit')
D13 = dev("The whole example is one command on a CPU (about 40 minutes). Results land in results.json, the posteriors in samples_0/1/2.npy and the figure in regime2_pre1915.png.", f"git clone https://{REPO}\ncd MW_REDISCOVER_GR\npip install torch pyro-ppl mpmath scipy matplotlib\npython3 run_regime2.py      # stages A-G\npython3 make_figure.py")
B = []

# ============================================================ cover
B.append(f'''<section class="cover"><div class="logo"><img src="logo.png"></div>
<div class="eyebrow">THE MODAK–WALAWALKAR (MW) FRAMEWORK · REGIME 2 · THE EXPERIMENT VALIDATOR</div>
<h1>MW: From Data<br>to Laws</h1><div class="sub">When the law is not known yet: Bayesian geometry returns the whole family of laws the data allows, then names the experiment that leaves one.</div>
<div class="chip">THE 1915 SKY · A FAMILY OF FIELD EQUATIONS · 1919 · CASSINI</div>
<div style="font-weight:800;font-size:15pt;margin-top:2pt">Regime 2 · companion to Edition 3</div>
<div class="auth">Rahul Modak<br>Dr Rahul Walawalkar<span>Co-developers of the Modak–Walawalkar (MW) framework · Bayesian Cybersecurity</span></div>
<div class="repos"><div class="rt">OPEN CODE FOR THIS BOOK · tap a link to open it</div><table>
<tr><td class="lk">Regime 2: the 1915 sky</td><td><a href="https://{REPO}">{REPO}</a></td></tr>
<tr><td class="lk">Regime 1 book (Edition 3)</td><td>MW: A New Mathematical Solver</td></tr>
<tr><td class="lk">Theory &amp; wind turbine</td><td><a href="https://github.com/RahulModak74/MW_Geometric_Intelligence">github.com/RahulModak74/MW_Geometric_Intelligence</a></td></tr>
<tr><td class="lk">Quantum gravity &amp; Kerr</td><td><a href="https://github.com/RahulModak74/QUANTUM_GRAVITY_WITH_MW">github.com/RahulModak74/QUANTUM_GRAVITY_WITH_MW</a></td></tr></table></div>
<div class="foot">Bayesian Cybersecurity Pvt Ltd, Thane · December 2026</div><div class="circle"></div></section>''')

# ============================================================ one page
B.append(f'''<section><h1 style="font-size:22pt;color:var(--blue)">Regime 2 in one page</h1>
<p class="big">MW has two regimes. In Regime 1 the law is known and MW solves it faster. In Regime 2 the law is not known, and MW finds which laws the data allows.</p>
{tbl(["", "Regime 1 · the solver", "Regime 2 · the experiment validator"], [
["<b>Starting point</b>", "A known PDE: DFN, Maxwell, Kohn–Sham", "Data, plus the laws known next door, written as priors"],
["<b>What is open</b>", "Parameters of a known law", "The law itself: open coefficients that span a space of theories"],
["<b>What MW returns</b>", "Answers with a confidence range, on a CPU", "A <b>family</b> of laws, the <b>residuals</b> no law explains, and the <b>experiment</b> that splits the family"],
["<b>How it ends</b>", "In production", "New data collapses the family to <b>one</b> law"],
["<b>Book</b>", "Edition 3: <i>MW: A New Mathematical Solver</i>", "This book"]])}
<h2>The worked example: Einstein's equations from the 1915 sky</h2>
<p>We gave MW only the four numbers Einstein had in November 1915: Newcomb's anomalous perihelion motions of Mercury, Venus, Earth and Mars. As priors we used only laws known before 1915. MW returned:</p>
{tbl(["", "Result"], [
["<b>1 · The equation, as an output</b>", "Perihelion advance = (2 + 2γ − β)/3 × 6πGM/(c²a(1−e²)), read off numerical orbits. The formula was never put in."],
["<b>2 · A family, not a point</b>", f"The 1915 data allows a whole ridge of theories: 2γ − β = {rng(P['two_gamma_minus_beta'])}. Einstein's general relativity lies on it. Nordström's 1913 theory does not."],
["<b>3 · The family as field equations</b>", "A one-parameter family of Einstein-like field equations, β₀ = −8(1 + α₀²), with Einstein's own equations as its α₀ = 0 member."],
["<b>4 · A residual it puts in the right place</b>", "Mars is +1.8σ off, and no member of the family can fix it. So the cause is the data, not gravity."],
["<b>5 · The experiment that decides</b>", "Light bending at the Sun's edge, predicted at 1.42″ [0.05, 2.93]. Measuring more planets would not help."],
["<b>6 · Family → one</b>", f"Held-out 1919 eclipse data, then 2003 Cassini: γ = {h2['gamma'][1]:.4f}, β = {rng(h2['beta'])}. One theory is left: Einstein 1915."]])}
<div class="quote">The data of 1915 did not pick Einstein. It picked a family with Einstein inside it, and it named the experiment that would leave only him.</div>
<p>Everything runs on a laptop CPU in about 40 minutes, from open code: <b>{REPO}</b>.</p>
</section>''')

# ============================================================ contents
TOC = [("PART 1 · TWO REGIMES", ["1 · What is Regime 2?", "2 · Why a family is the right answer"]),
       ("PART 2 · THE WORKED EXAMPLE: EINSTEIN FROM THE 1915 SKY", ["3 · The question and the four numbers", "4 · Priors: only what was known before 1915",
        "5 · The solver, and the equation it gives back", "6 · The family the sky allows", "7 · The family as field equations",
        "8 · Residuals: what no law in the family explains", "9 · The deciding experiment, and the collapse to one", "10 · Gates: how we know the machinery is right"]),
       ("PART 3 · WHY IT MATTERS", ["11 · Families, not points: the relevance", "12 · Where Regime 2 goes next", "13 · Running Regime 2 on your own problem"]),
       ("BACK MATTER", ["Appendix · The run log", "Sources and glossary"])]
t = '<section class="chap"><h1 style="font-size:22pt;color:var(--blue)">Contents</h1><table class="toc">'
for h, it in TOC:
    t += f'<tr><td class="p">{h}</td></tr>' + "".join(f"<tr><td>{x}</td></tr>" for x in it)
B.append(t + "</table></section>")

# ============================================================ PART 1
B.append(part("PART 1", "Two regimes", "One framework, two jobs: solve a known law fast, or find which laws the data allows."))

B.append(ban("PART 1 · CHAPTER 1", "What is Regime 2?", "When the law is not known yet, MW becomes an experiment validator.") + f'''
{who("Physicists, R&amp;D heads, research funders", "most of the hard questions in science and engineering are Regime 2 questions")}
{ans("Regime 1 takes a known law and solves it fast. Regime 2 takes data and the laws known nearby, and returns three things: the family of laws the data allows, the residuals no member explains, and the experiment that would split the family. In our March 2026 article this was called Mode 2.")}
<h2>Two regimes of one framework</h2>
<p>Edition 3, <i>MW: A New Mathematical Solver</i>, is about <b>Regime 1</b>. The law is known: the Doyle–Fuller–Newman equations for a battery, Maxwell's equations for radio. MW writes the law as Bayesian priors, learns the manifold of valid states once, and answers on a CPU with a confidence range.</p>
<p><b>Regime 2</b> starts one step earlier, before the law is known. What we have is data, plus the laws that are already known around the question. MW writes those known laws as priors and leaves the unknown part open as coefficients. Each setting of the open coefficients is a different theory, so the open coefficients span a <b>space of theories</b>. The Bayesian posterior over that space is the answer.</p>
{fig("fig/regimes.png", "Figure 1.1 — Regime 1 (top) solves a known law. Regime 2 (bottom) finds which laws the data allows, and which experiment would decide between them.")}
<h2>Why we call it the experiment validator</h2>
<p>A posterior over theories does three jobs that a single fitted equation cannot:</p>
{tbl(["Output", "What it tells a scientist"], [
["<b>The family</b>", "Every law the data allows, with how strongly. If the family is wide, the data has not decided yet, and MW says so."],
["<b>The residuals</b>", "What no member of the family can explain. A residual like this points outside the theory: to the data, the instrument or a missing effect."],
["<b>The deciding experiment</b>", "Which measurement splits the family, and what each member predicts for it. That is the experiment worth funding."]])}
<p>So Regime 2 validates experiments in both directions. Before an experiment, it says which one is worth doing and what result each theory predicts. After the experiment, it says which theories survived.</p>
{good("THE SHORT VERSION", "Regime 1: law known → MW solves it. Regime 2: law unknown → MW returns the family of laws, the residuals and the deciding experiment, and new data collapses the family to one.")}
</section>''')

B.append(ban("PART 1 · CHAPTER 2", "Why a family is the right answer", "A point answer hides what the data cannot decide. A family shows it.") + f'''
{who("Anyone who has fitted an equation to data", "a single best-fit law can be confidently wrong, and nothing in it warns you")}
{ans("When data constrains only a combination of unknowns, there are many laws that fit equally well. A method that returns one equation picks one of them, often by accident. A Bayesian method returns all of them, and that is both the honest answer and the useful one: the shape of the family tells you what to measure next.")}
<h2>The problem with one answer</h2>
<p>Most equation-discovery methods return one law: symbolic regression, neural networks fitted to data, inverse solvers. That works when the data pins the law down. It fails silently when the data only constrains a combination of unknowns. The method still returns one equation, with a tight error bar, and the error bar is about the fit, not about the choice between equally good laws.</p>
<p>The 1915 sky is exactly this case. Perihelion data constrains only the combination 2γ − β. Any point-answer method given that data returns one point on a line of equally good theories. It may land on Einstein. It may land anywhere else on the line. Either way, nothing in the answer tells you that the line exists.</p>
<h2>What a family gives you</h2>
{tbl(["Point answer", "MW family"], [
["One equation", "Every equation the data allows, each with a weight"],
["A confidence range on the fit", "A range across theories as well as within a theory"],
["No guidance on what to measure next", "The direction across the family is the measurement to make next"],
["A residual is just an error", "A residual that no member can explain points outside the theory"],
["New data: refit from scratch", "New data: the same posterior narrows, from a family toward one"]])}
<div class="quote">Science moves from a family of theories to one theory, one experiment at a time. Regime 2 makes that process explicit and computable.</div>
<h2>This is how physics actually went</h2>
<p>Einstein did not go straight to his 1915 equations. In 1913 he and Grossmann published the <i>Entwurf</i> theory. That year Einstein and Besso computed its Mercury perihelion: about 18″ per century, far short of the 43″ observed. In 1913 Nordström had a scalar theory of gravity that predicted the perihelion moving backwards. In 1911 Einstein predicted light bending of about half the value he later found. Physics between 1911 and 1915 was a family of candidate theories, and the data and the experiments narrowed it down. Chapters 3 to 9 rerun that history with MW, from the data alone.</p>
</section>''')

# ============================================================ PART 2
B.append(part("PART 2", "The worked example: Einstein from the 1915 sky", "Four numbers from 1895, laws known before 1915, and nothing else."))

B.append(ban("PART 2 · CHAPTER 3", "The question and the four numbers", "The data Einstein had in November 1915.") + f'''
{who("Physicists and sceptics", "a discovery claim is only as strong as the data it starts from")}
{ans("Our only fitted data is the table Einstein printed in his perihelion paper of 18 November 1915: Simon Newcomb's 1895 anomalous perihelion motions of the four inner planets. No synthetic orbits and no later data enter the fit.")}
<h2>The question</h2>
<p>Since Le Verrier in 1859, astronomers knew that Mercury's orbit turns slowly in space faster than Newton's gravity, with all the planets included, can explain. Le Verrier proposed an unseen planet, Vulcan, to explain it. Nobody found Vulcan. By 1895 Newcomb had measured the excess carefully for all four inner planets.</p>
<p>The question we ask MW is the Regime 2 question: <b>given this data and the laws known in 1915, which laws of gravity are allowed?</b></p>
<h2>The four numbers</h2>
<p>Newcomb reported each excess as e·dπ/dt: the eccentricity times the extra perihelion motion, in arcseconds per century.</p>
{tbl(["Planet", "e · dπ/dt (″ per century)", "Eccentricity e", "Excess perihelion motion (″ per century)"], [
["<b>Mercury</b>", "+8.48 ± 0.43", "0.2056", "+41.2 ± 2.1"],
["<b>Venus</b>", "−0.05 ± 0.25", "0.0068", "−7 ± 37"],
["<b>Earth</b>", "+0.10 ± 0.13", "0.0167", "+6 ± 8"],
["<b>Mars</b>", "+0.75 ± 0.35", "0.0934", "+8.0 ± 3.7"]])}
<p>Only Mercury has a clear signal. The other three are mostly noise, and that is useful: a good method has to handle noisy data honestly, not only clean data.</p>
{note("WHAT CHANGED FROM OUR FIRST ATTEMPT", "Our first GR rediscovery (MW_Geometric_Intelligence/REDISCOVER_GR) fitted 2,500 synthetic orbits generated from the 6π perihelion formula itself, so the formula it found had been put in. This version fits only the four real numbers above, and the solver contains no perihelion formula.")}
</section>''')

B.append(ban("PART 2 · CHAPTER 4", "Priors: only what was known before 1915", "Known laws fix the structure. Two coefficients stay open.") + f'''
{who("Sceptics", "if the priors contain general relativity, the result is circular")}
{ans("Three laws known before 1915 fix the form of gravity around the Sun up to two open numbers, γ and β. Nothing in the priors prefers Einstein: the open box contains Einstein 1915, Nordström 1913, Einstein 1911 and every theory in between.")}
<h2>Laws as priors</h2>
{tbl(["Law known before 1915", "What it fixes"], [
["<b>Eötvös (1889; 1906–09)</b>: all bodies fall the same way, to about 1 part in 10⁸", "Gravity can be described as a geometry that every body follows: a <b>metric</b>"],
["<b>Michelson–Morley (1887); special relativity (1905)</b>", "Far from the Sun, space and time are flat (Minkowski)"],
["<b>Newton and Kepler</b>", "To first order, the time part of the geometry gives Newton's inverse-square pull"]])}
<p>Together these fix the geometry around the Sun to this form, with U = GM/(c²r):</p>
<div class="quote" style="font-size:11.5pt">ds² = −(1 − 2U + 2βU²) c²dt² + (1 + 2γU)(dr² + r²dΩ²)</div>
<p>Two numbers are left open, because nothing before 1915 measured them:</p>
{tbl(["Open coefficient", "Meaning", "Prior"], [
["<b>γ</b>", "How much space is curved by a unit of mass", "uniform on [−2, 3]"],
["<b>β</b>", "How non-linear gravity is in the time part of the geometry", "uniform on [−3, 4]"]])}
<h2>Which theories live in the box</h2>
{tbl(["Theory", "γ", "β", "In the box?"], [
["Einstein 1915 (general relativity)", "1", "1", "yes"],
["Nordström 1913 (scalar gravity)", "−1", "½", "yes"],
["Einstein 1911 (light bending half of GR)", "0", "any", "yes"],
["Scalar–tensor theories (Chapter 7)", "below 1", "any", "yes"]])}
<p>The prior is flat over the whole box. Einstein's point is one point among many, with no extra weight.</p>
{lane("The box is a modelling choice: a metric with two open coefficients. Einstein is inside it, as he must be for any method to find him. What we claim is what the data does inside the box, not that the box was found by MW.")}
</section>''')

B.append(ban("PART 2 · CHAPTER 5", "The solver, and the equation it gives back", "Orbits are computed from the geometry. The law comes out as an output.") + f'''
{who("Physicists and engineers", "if the formula is put in, nothing is discovered")}
{ans("For 600 random theories in the box, MW's solver traces planetary orbits and light rays through the geometry, numerically, with no perihelion or bending formula anywhere. A plain least-squares read-out of the results returns the laws: perihelion ∝ 2 + 2γ − β, light bending ∝ 2 + 2γ, with β dropping out.")}
<h2>The solver</h2>
<p>For each (γ, β), the solver integrates the exact geodesic equations of the geometry in Chapter 4: bound orbits for planets, light rays for bending. It uses 60-digit arithmetic, because Mercury's extra turn per orbit is only 5 parts in 10⁷ of a circle. As known-truth checks before any fitting, it reproduces the textbook values:</p>
{tbl(["Check", "Solver", "Known value"], [
["Mercury perihelion, Einstein 1915 (γ = β = 1)", "42.98″ per century", "43.0″"],
["Mercury perihelion, Nordström 1913 (γ = −1, β = ½)", "−7.16″ per century", "−1/6 of Einstein"],
["Light bending at the Sun's edge, Einstein 1915", "1.751″", "1.75″"],
["Light bending, γ = 0 (Einstein 1911, Newtonian)", "0.876″", "0.87″"]])}
<h2>The equation, read back from the data</h2>
<p>We fit the solver's results against a neutral library of terms {{1, γ, β, γ², β², γβ, e², 1/a}}. Every term except three comes out as zero:</p>
{tbl(["Observable", "Read-out from solver data", "As a law"], [
["Perihelion advance per orbit × a(1−e²)/2π", "<b>2.000 + 2.000 γ − 1.000 β</b>", "Δφ = (2 + 2γ − β)/3 × 6πGM / (c²a(1−e²))"],
["Light bending × closest distance", "<b>2.000 + 2.000 γ</b>", "δ = (1 + γ)/2 × 4GM / (c²r₀)"]])}
{fig("fig/readout.png", "Figure 5.1 — Left: the perihelion shift from numerical orbits against the read-out law, for 150 theories never used in the fit. Right: the same for light bending. The points sit on the line to 1 part in 10⁴.")}
<p>For Einstein's γ = β = 1 the first law is the famous 6πGM/(c²a(1−e²)). Here it comes out as one member of a two-parameter law, from computed orbits. The second law shows something the first hides: light does not care about β.</p>
<h2>The manifold</h2>
<p>As in Regime 1, MW then learns a smooth surrogate of the solver over the whole theory space: a small neural network, trained on 480 solver runs and tested on 120 it never saw. Its largest held-out error is 0.013, about 0.4% of Mercury's value. The inference in the next chapters runs on this learned surface.</p>
{D5}
</section>''')

B.append(ban("PART 2 · CHAPTER 6", "The family the sky allows", "The 1915 data picks a ridge of theories, not a point.") + f'''
{who("Everyone", "this is the central result")}
{ans(f"Given Newcomb's four numbers, the posterior is a narrow ridge across the box: 2γ − β = {rng(P['two_gamma_minus_beta'])}, with γ and β {P['corr_gamma_beta']:.3f} correlated. General relativity lies on the ridge. Nordström's theory is far off it. Along the ridge, the 1915 data cannot tell the theories apart.")}
<h2>The posterior</h2>
<p>MW samples the posterior over (γ, β) with the No-U-Turn sampler in Pyro: 4,000 samples, likelihood from the learned manifold, data = Newcomb's four numbers with their quoted errors.</p>
{tbl(["Quantity", "Posterior, median [95% range]"], [
["γ alone", rng(P["gamma"])],
["β alone", rng(P["beta"])],
["<b>2γ − β</b>", f"<b>{rng(P['two_gamma_minus_beta'])}</b>"],
["Perihelion factor (2 + 2γ − β)/3, Einstein = 1", rng(P["perihelion_factor"])],
["Correlation of γ and β", f"{P['corr_gamma_beta']:.3f}"]])}
{fig("fig/family_to_one.png", "Figure 6.1 — Left: the theories the 1915 data allows form a ridge (dashed line: 2γ − β = 1). Einstein's general relativity (star) is on it; Nordström 1913 (cross) is not. Middle and right: what held-out data does later (Chapter 9).")}
<h2>Reading the ridge</h2>
<p>γ alone is almost unconstrained: anything from −0.95 to 2.34. β alone is unconstrained too. But one combination is pinned: the perihelion factor is 0.96 [0.87, 1.06]. The data has measured one number, and that number fixes a line of theories, not a point.</p>
<p>This is the honest answer. Every point on the ridge predicts the same perihelion motion for every planet, so no perihelion measurement can separate them. A method that returned one point here would be reporting a choice the data never made.</p>
<h2>What is excluded</h2>
{tbl(["Theory", "Perihelion factor", "Verdict"], [
["Einstein 1915", "1", "on the ridge (allowed)"],
["Nordström 1913", "−1/6 (moves backwards)", "<b>excluded</b>, about 23σ from Newcomb's Mercury"],
["Newton (no relativistic term)", "0", "<b>excluded</b>, about 20σ"]])}
{good("THE FINDING", "The 1915 sky allows a family of theories, a ridge with general relativity on it. It does not allow Nordström or Newton. It cannot yet tell the members of the family apart.")}
</section>''')

B.append(ban("PART 2 · CHAPTER 7", "The family as field equations", "The ridge is a family of Einstein-like field equations, with Einstein's as one member.") + f'''
{who("Theoretical physicists", "a family of metrics is interesting; a family of field equations is a statement about the laws themselves")}
{ans("Each point on the ridge can be produced by a field equation. Scalar–tensor field equations give the ridge exactly when their two coupling constants obey β₀ = −8(1 + α₀²). That is a one-parameter family of Einstein-like field equations that all reproduce the 1915 sky. Einstein's equations are its α₀ = 0 member.")}
<h2>From (γ, β) to field equations</h2>
<p>A wide class of gravity theories adds one scalar field φ to Einstein's geometry. In the form studied by Damour and Esposito-Farèse, the field equations are</p>
<div class="quote" style="font-size:11.5pt">G<sub>μν</sub> = 2∂<sub>μ</sub>φ ∂<sub>ν</sub>φ − g<sub>μν</sub>(∂φ)² + 8πG T*<sub>μν</sub>, &nbsp;with matter feeling the geometry A²(φ)g, A = exp(α₀φ + ½β₀φ²)</div>
<p>Two numbers set the theory: α₀, how strongly the scalar couples to matter, and β₀, how that coupling bends. They map onto our coefficients as</p>
<div class="quote" style="font-size:11.5pt">γ − 1 = −2α₀² / (1 + α₀²), &nbsp;&nbsp; β − 1 = β₀α₀² / (2(1 + α₀²)²)</div>
<p>Put these into the ridge 2γ − β = 1 and the whole family comes out in one line:</p>
<div class="quote">β₀ = −8 (1 + α₀²)</div>
{fig("fig/field_family.png", "Figure 7.1 — Every posterior sample mapped to field equations (grey) sits on the exact family β₀ = −8(1 + α₀²) (red). Moving left along the curve, the scalar coupling vanishes and the field equations become Einstein's.")}
<h2>What the posterior says about the family</h2>
{tbl(["Quantity", "Posterior, median [95% range]"], [
["Share of the posterior representable by these field equations (γ &lt; 1)", f"{F['fraction_representable']*100:.0f}%"],
["β₀ relative to the exact family −8(1 + α₀²)", rng(F["beta0_over_ridge"])],
["α₀² (scalar coupling strength)", rng(F["alpha0_sq"], 3)]])}
<p>The other {100-F['fraction_representable']*100:.0f}% of the posterior has γ &gt; 1, which needs a scalar with the opposite sign of energy. The 1915 data does not exclude it either.</p>
<h2>Where an alternative to Einstein can live</h2>
<p>Lovelock's theorem (1971) says that in four dimensions, the only field equations built from the geometry alone, with at most second derivatives, are Einstein's (plus a cosmological constant). So the family cannot live in the geometry alone. It has to live in how matter couples to gravity: an extra field such as φ. That is a sharp, useful statement. It tells a theorist exactly where a rival to general relativity must be built, and it came out of four numbers from 1895.</p>
{good("THE FINDING", "The 1915 sky allows a one-parameter family of field equations, β₀ = −8(1 + α₀²), with Einstein's equations at α₀ = 0. Regime 2 found the family; Chapter 9 shows later data reducing it to Einstein.")}
</section>''')

B.append(ban("PART 2 · CHAPTER 8", "Residuals: what no law in the family explains", "Mars is off, and MW says the cause is not gravity.") + f'''
{who("Anyone looking for new physics", "most anomalies are data problems; telling the two apart saves years")}
{ans("At the best member of the family, Mercury, Venus and Earth fit within half a σ. Mars is +1.8σ off. Every member of the family scales all four planets by the same factor, so no member can fix Mars. The residual points outside gravity: to Newcomb's planetary model for Mars. Modern ephemerides agree with general relativity for Mars.")}
{fig("fig/residuals.png", "Figure 8.1 — Residuals of Newcomb's 1895 data against the best member of the family. Only Mars stands out.", 75)}
<h2>Two kinds of residual</h2>
<p>In Regime 2 a residual is not just an error. It is a question: could any member of the family explain it?</p>
{tbl(["Residual", "Can a member of the family explain it?", "What it points to"], [
["Mercury's 43″ against Newton", "Yes: the whole ridge explains it", "A change in the law of gravity"],
["Mars at +1.8σ", "No: every member predicts the same ratio across planets", "Something outside gravity: planetary masses, perturbations, the data"]])}
<p>History had both cases. Le Verrier explained Mercury with matter, the planet Vulcan, and was wrong: the cause was the law of gravity. For Mars, a change in the law would have been the wrong move. MW sorts the two automatically, because it checks each residual against the whole family, not against one fitted law.</p>
{good("THE FINDING", "A residual the family can absorb points to new physics. A residual the family cannot absorb points to the data or a missing effect. Mercury is the first kind; Mars is the second.")}
</section>''')

B.append(ban("PART 2 · CHAPTER 9", "The deciding experiment, and the collapse to one", "The posterior names the experiment. Held-out data then leaves one theory.") + f'''
{who("Experimenters and research funders", "an experiment is worth funding when the theories still in play disagree about its result")}
{ans(f"MW asks each member of the family what it predicts for every experiment available. Perihelion measurements of any planet: all members agree, so they cannot decide. Light bending: members disagree, from 0.05″ to 2.93″, so it decides. Then we add data held out from the fit: 1919 eclipse plates, then Cassini (2003). The family collapses to γ = {h2['gamma'][1]:.4f}: Einstein.")}
<h2>Which experiment splits the family?</h2>
<p>For each candidate experiment, we compute the spread of predictions across the 1915 posterior. An experiment whose result the whole family agrees on cannot decide between them, however precise it is.</p>
{tbl(["Experiment", "Depends on", "Prediction across the 1915 family (× Einstein's value)", "Splits the family?"], [
["Better Mercury perihelion", "2γ − β", "0.96 [0.87, 1.06] for every member", "<b>No</b>: along the ridge, all agree"],
["Venus, Earth, Mars perihelion", "2γ − β", "same ratio as Mercury", "<b>No</b>"],
["Gravitational redshift", "first-order time geometry, fixed by Newton", "1 for every member", "<b>No</b>: tests the priors, not the family"],
["<b>Light bending at the Sun's edge</b>", "γ only", "<b>0.81 [0.03, 1.67]</b>", "<b>Yes</b>"],
["Radar time delay (Shapiro, proposed 1964)", "γ only", "0.81 [0.03, 1.67]", "Yes"],
["Lunar ranging (Nordtvedt effect, 1968)", "4β − γ − 3", "−2.1 [−13.2, 9.8]; Einstein: 0", "Yes"]])}
<p>The only experiment of this list available around 1915 that splits the family is light bending. That is exactly the experiment history pursued: Freundlich's eclipse expedition to Crimea in August 1914 was cut off by the outbreak of war, and the British expeditions to Sobral and Príncipe measured it in May 1919.</p>
{fig("fig/deciding.png", "Figure 9.1 — Grey: MW's prediction of light bending from the 1915 data alone, wide because nothing before 1915 measured γ. Red: the 1919 measurements, never used in the fit. Amber: the posterior after adding them.")}
<h2>The collapse to one</h2>
<p>We now add held-out data, one step at a time. Nothing about the model changes; the same posterior just gets more evidence.</p>
{tbl(["Data used", "γ", "β", "Light bending (″)"], [
["1915: Newcomb 1895 only", rng(P["gamma"]), rng(P["beta"]), f"{R['predicted_deflection_pre1915'][1]:.2f} [{R['predicted_deflection_pre1915'][0]:.2f}, {R['predicted_deflection_pre1915'][2]:.2f}]"],
["+ 1919 eclipse: Sobral 1.98 ± 0.12″, Príncipe 1.61 ± 0.30″", rng(h1["gamma"]), rng(h1["beta"]), rng(h1["deflection"])],
["+ 2003 Cassini: γ − 1 = (2.1 ± 2.3) × 10⁻⁵", rng(h2["gamma"], 4), rng(h2["beta"]), rng(h2["deflection"], 4)]])}
<p>Light bending fixes γ. The 1915 ridge then fixes β, because 2γ − β was already measured. What is left is one theory: γ = 1 and β = 1.11 [0.84, 1.42], with Einstein's β = 1 inside the range. (The width of β comes from Newcomb's 1895 Mercury value; modern perihelion data narrows β to about 1 part in 10⁴.)</p>
{good("THE FINDING", "Family first, then one. The 1915 data gives a family of laws with Einstein inside it; MW names light bending as the experiment that splits it; held-out 1919 and Cassini data leave only Einstein's general relativity.")}
</section>''')

g = R["gates_known_truth"]
B.append(ban("PART 2 · CHAPTER 10", "Gates: how we know the machinery is right", "Known-truth tests before any claim.") + f'''
{who("Reviewers", "a posterior is only as good as the machinery that produced it")}
{ans("Every stage has a test with a known answer. The solver reproduces textbook values. The learned manifold matches the solver on runs it never saw. On synthetic data generated by known theories, the posterior recovers the truth every time, and data from Nordström's theory rules out Einstein.")}
{tbl(["Gate", "Test", "Result"], [
["Solver", "Einstein and Nordström perihelia, light bending (Chapter 5)", "PASS"],
["Equation read-out", "150 theories never used in the fit", "max error 1 part in 10⁴ · PASS"],
["Learned manifold", "120 held-out solver runs", f"max error {R['surrogate_heldout_max_abs_err']:.3f} (≈0.4% of Mercury) · PASS"],
["Known truth: Einstein data", f"2γ − β recovered: true 1, 95% range {g['GR (1,1)']['ci95']}", "PASS"],
["Known truth: Nordström data", f"true −2.5, 95% range {g['Nordstrom (-1,0.5)']['ci95']}; Einstein excluded", "PASS"],
["Known truth: an off-Einstein ridge point (γ = 0.4, β = −0.2)", f"true 1, 95% range {g['ridge (0.4,-0.2)']['ci95']}", "PASS"],
["Light-bending read-out vs solver", "200 posterior samples, direct null-geodesic runs", f"max difference {R['deflection_readout_vs_solver_max_abs']:.1e}″ · PASS"]])}
<p>The third known-truth test matters most. Data generated by a theory that is <i>not</i> Einstein, but sits on the ridge, gives the same posterior as Einstein's data. That is the family, shown from the other side: from perihelia alone, no method could tell those two worlds apart.</p>
{lane("What this work shows: with real 1895 data and only pre-1915 laws as priors, MW returns the perihelion law as an output, a family of Einstein-like field equations with Einstein inside, a residual it correctly places outside gravity, and the experiment that decides, which held-out data then settles on Einstein. What it does not claim: that the 1915 data alone singles out Einstein. It cannot, for any method, because perihelia measure only 2γ − β. The 1919 errors are used as quoted (±0.12″, ±0.30″); if they are probable errors, σ is about 1.5 times larger. The Sobral astrographic plates (0.93″), set aside by Eddington, are not included.")}
</section>''')

# ============================================================ PART 3
B.append(part("PART 3", "Why it matters", "A family of laws, the residuals and the deciding experiment: the outputs science and engineering actually need."))

B.append(ban("PART 3 · CHAPTER 11", "Families, not points: the relevance", "What changes when a discovery method returns the family.") + f'''
{who("Research leaders, funders, AI-for-science teams", "the cost of science is mostly the cost of experiments, and of chasing the wrong theory")}
{ans("Regime 2 gives four things a single fitted law cannot: honesty about what the data has decided, a direction for the next experiment, a way to sort real anomalies from data problems, and a clean path from many theories to one as data arrives. The 1915 example shows all four on a famous case, with the right answer known.")}
<h2>1 · It says what the data has not decided</h2>
<p>The most expensive mistake in research is to believe a question is settled when the data has only settled part of it. A family makes the unsettled part visible. In 1915, the ridge says: one number about gravity is known; another is not.</p>
<h2>2 · It chooses the next experiment</h2>
<p>Experiments cost money and years. Regime 2 ranks them by how much the theories still in play disagree about the result. In the 1915 case it says more planets are worthless and light bending is decisive. The same calculation applies to any lab plan: which test, at which conditions, splits the family of laws still allowed?</p>
<h2>3 · It sorts anomalies</h2>
<p>A residual that some member of the family can absorb points to new physics. A residual that no member can absorb points to the data, the instrument or a missing effect. Mercury was the first kind; Mars was the second. For engineering data the second kind is common: a faulty sensor, a logging error, an unmodelled load.</p>
<h2>4 · It ends in one law</h2>
<p>The family is not the end. Each new piece of data narrows the same posterior, without refitting a new model, until one law is left, as 1919 and Cassini did here. Discovery becomes a running Bayesian update, and a computer can track it.</p>
<div class="quote">Regime 1 makes known physics fast. Regime 2 makes unknown physics decidable.</div>
<h2>Why the 1915 sky is the right proof</h2>
{tbl(["Property", "Why it matters for a proof"], [
["The answer is known", "We can check that the family contains the truth and that later data finds it"],
["The data is real and public", "Four numbers anyone can verify in Einstein's 1915 paper"],
["The degeneracy is real", "Perihelia measure only 2γ − β: a true test of whether a method reports a family or fakes a point"],
["The deciding experiments happened", "1919 and Cassini are genuine held-out tests, made after the data"]])}
</section>''')

B.append(ban("PART 3 · CHAPTER 12", "Where Regime 2 goes next", "Anywhere the law is partly known and the data is expensive.") + f'''
{who("Industry R&amp;D and science teams", "most real problems are partly known laws plus costly data")}
{ans("Regime 2 fits any problem where neighbouring laws are known, the exact law is not, and experiments are costly. These are the areas where we will apply it next. They are directions, not results yet.")}
{tbl(["Area", "Known laws (priors)", "Open part (the family)", "Deciding experiment", "Status"], [
["<b>New battery chemistries</b> (Na-ion, new LFP grades)", "Conservation, electrochemistry, Arrhenius temperature laws", "The ageing law: how fade depends on temperature, C-rate and depth", "Which test conditions split the ageing laws, before months of cycling", NEXT],
["<b>Field failures</b>", "The physics of the healthy device", "Candidate failure mechanisms", "Which measurement tells them apart", NEXT],
["<b>Materials and chemistry</b>", "Quantum mechanics, DFT for the parts we can compute", "Correction terms, unmodelled interactions", "Which sample or condition to measure next", NEXT],
["<b>Grid and plant physics (OT security)</b>", "Power and energy balance", "Faults versus manipulation", "Which signal splits fault from attack", NEXT],
["<b>Gravity and cosmology</b>", "General relativity in tested regimes", "Strong-field and large-scale extensions", "Which observation splits the family", NEXT]])}
<h2>The battery case in one paragraph</h2>
<p>Edition 3's DFN family is Regime 1: the battery law is known and MW solves it. For a new chemistry, the ageing law is not known yet. Regime 2 writes the known parts as priors, leaves the ageing exponents open, and fits the first weeks of data. The result is a family of ageing laws, and a ranking of test conditions by how much the family disagrees about them. The lab then runs the tests that split the family first.</p>
</section>''')

B.append(ban("PART 3 · CHAPTER 13", "Running Regime 2 on your own problem", "Eight steps, the same as the 1915 example.") + f'''
{who("Engineers and scientists", "the recipe matters more than the example")}
{ans("Write the known laws as priors; leave the unknown law open as coefficients; compute the observables with a trusted solver across the open space; read the law back; learn the manifold; pass known-truth gates; sample the posterior; then read the family, the residuals and the deciding experiment.")}
{tbl(["Step", "What you do", "In the 1915 example"], [
["1 · Priors", "Write the laws you trust as structure", "Eötvös, special relativity, Newton → a metric"],
["2 · Open coefficients", "Leave the unknown part open, with wide priors", "γ, β uniform over a wide box"],
["3 · Solver", "Compute observables across the open space with a trusted solver", "Exact geodesics, 60-digit arithmetic"],
["4 · Read-out", "Fit the solver results on a neutral library of terms", "2 + 2γ − β and 2 + 2γ"],
["5 · Manifold", "Learn a smooth surrogate; test it on held-out runs", "Max error 0.4% of Mercury"],
["6 · Gates", "Synthetic data from known theories must be recovered", "Einstein, Nordström, an off-Einstein point"],
["7 · Posterior", "Sample over the open space with the real data", "Pyro NUTS, 4,000 samples"],
["8 · Read it", "The family, the residuals, the deciding experiment; then add data", "Ridge; Mars; light bending; 1919 and Cassini"]])}
{D13}
{good("THE SHORT VERSION", "Known laws as priors, unknown law as open coefficients, a trusted solver, gates, a posterior. Read the family, the residuals and the deciding experiment. Then let new data take the family to one.")}
</section>''')

# ============================================================ back matter
log = H.escape(open(f"{RUN}/run_log.txt").read())
B.append(ban("APPENDIX", "The run log", "Unedited output of run_regime2.py, Linux laptop, Intel CPU.") + f'<pre style="font-size:7.2pt;white-space:pre-wrap">{log}</pre></section>')
B.append(ban("BACK MATTER", "Sources and glossary", "Where the numbers come from, and the words we use.") + tbl(["Source", "Used for"], [
["S. Newcomb, <i>The Elements of the Four Inner Planets and the Fundamental Constants of Astronomy</i>, Suppl. American Ephemeris (1895)", "The four fitted numbers"],
["A. Einstein, “Erklärung der Perihelbewegung des Merkur aus der allgemeinen Relativitätstheorie”, Sitzungsber. Preuss. Akad. Wiss. (18 Nov 1915) 831–839", "The table of Newcomb's values as Einstein used them"],
["F. W. Dyson, A. S. Eddington, C. Davidson, Phil. Trans. R. Soc. A 220 (1920) 291", "1919 light bending (held out)"],
["B. Bertotti, L. Iess, P. Tortora, Nature 425 (2003) 374", "Cassini γ (held out)"],
["T. Damour, G. Esposito-Farèse, Class. Quantum Grav. 9 (1992) 2093", "Scalar–tensor field equations and their γ, β"],
["D. Lovelock, J. Math. Phys. 12 (1971) 498", "Uniqueness of Einstein's equations in four dimensions"],
["C. M. Will, <i>Theory and Experiment in Gravitational Physics</i>; Living Rev. Relativ. 17 (2014) 4", "γ, β framework; Nordström's values"],
["R. Modak, R. Walawalkar, Zenodo preprint, DOI 10.5281/zenodo.19304813", "The MW framework"]]) + "<h2>Glossary</h2>" + tbl(["Term", "Meaning"], [
["Regime 1", "MW with a known law: learn its manifold once, answer fast. Edition 3."],
["Regime 2", "MW with an unknown law: the posterior over a space of theories. This book."],
["Family", "The set of laws the data allows, with their weights: the Bayesian posterior over theories."],
["Ridge", "A family shaped like a line: the data fixes one combination of unknowns but not each one."],
["γ, β", "How much mass curves space, and how non-linear gravity is in time. Einstein: γ = β = 1."],
["Perihelion", "A planet's closest point to the Sun. Its slow turning tests the law of gravity."],
["Field equations", "The equations that say how matter shapes the geometry. Einstein's: G<sub>μν</sub> = 8πG T<sub>μν</sub>."],
["Scalar–tensor theory", "Gravity with Einstein's geometry plus one extra field φ that couples to matter."],
["Residual", "What the best law leaves unexplained, in units of the measurement error σ."],
["Held-out data", "Data kept out of the fit and used only afterwards, as a test."],
["NUTS", "No-U-Turn Sampler: the standard way to draw samples from a Bayesian posterior."]]) + "</section>")

html = f'<!doctype html><html><head><meta charset="utf-8"><title>{TITLE}</title><style>{css}</style></head><body>{"".join(B)}</body></html>'
open("book.html", "w").write(html)
print("book.html", len(html))
