#!/usr/bin/env python3
"""Rediscovering General Relativity -- the MW story (Regime 2).
Build (from this folder):  python3 make_figs.py && python3 build_book.py && python3 render.py $PWD/book.html $PWD/../Rediscovering_General_Relativity_MW_Book.pdf"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
RUN = os.path.abspath(os.path.join(HERE, ".."))
R = json.load(open(f"{RUN}/results.json"))
REPO = "github.com/RahulModak74/REDISCOVER_GR_REGIME2"
TITLE = "Rediscovering General Relativity"
FOOT = "Rediscovering General Relativity   ·   *MW = Modak–Walawalkar framework"

def fig(n, cap, w=None):
    st = f' style="max-width:{w}%"' if w else ""
    return f'<div class="fig"><img src="{n}"{st}><div class="c">{cap}</div></div>'
def ban(k, t, sub): return f'<section class="chap"><div class="ban"><div class="k">{k}</div><h1>{t}</h1><i>{sub}</i></div>'
def part(k, t, sub): return f'<section class="pt"><div class="k">{k}</div><h1>{t}</h1><p>{sub}</p></section>'
def good(h, t): return f'<div class="good"><div class="t">{h}</div>{t}</div>'
def dev(t, code=None):
    c = f"<pre>{code}</pre>" if code else ""
    return f'<div class="dev"><div class="t">FOR DEVELOPERS</div>{t}{c}</div>'
def quote(t): return f'<div class="quote">{t}</div>'
def tiles(*xs): return '<div class="tiles">' + "".join(f'<div class="tile"><b>{a}</b><span>{b}</span></div>' for a, b in xs) + "</div>"
css = open("style.css").read().replace("Bayesian Geometry vs GPU Clusters · Edition 2", FOOT)
css += """.tiles{display:flex;gap:8pt;margin:12pt 0 14pt}.tile{flex:1;background:var(--bll);border-radius:8pt;padding:10pt 8pt;text-align:center}
.tile b{display:block;font-size:21pt;line-height:1.1;color:var(--blue);font-weight:800;margin-bottom:3pt}.tile span{font-size:8.6pt;line-height:1.3;display:block}
.story p{font-size:10.6pt;line-height:1.55}.eq{font-size:14pt;font-weight:800;color:var(--blue);text-align:center;margin:10pt 0}"""
B = []
CODE = '''git clone https://{REPO}
cd REDISCOVER_GR_REGIME2
pip install -r requirements.txt
python3 run_regime2.py      # about 40 minutes on a laptop CPU
python3 make_figure.py'''

# ---------------------------------------------------------------- cover
B.append(f'''<section class="cover"><div class="logo"><img src="logo.png"></div>
<div class="eyebrow">THE MODAK–WALAWALKAR (MW*) FRAMEWORK · *MW = MODAK–WALAWALKAR</div>
<h1>Rediscovering<br>General Relativity</h1>
<div class="sub">We gave a computer only what the world knew before Einstein. It found his gravity, and something bigger: a whole family of Einstein-like universes, and the one experiment that leaves just one.</div>
<div class="chip">MERCURY · A FAMILY OF UNIVERSES · THE 1919 ECLIPSE · ONE SURVIVOR</div>
<div class="auth">Rahul Modak<br>Dr Rahul Walawalkar<span>Co-developers of the Modak–Walawalkar (MW) framework · Bayesian Cybersecurity</span></div>
<div class="repos"><div class="rt">RUN IT YOURSELF · open code, a laptop, 40 minutes</div><table>
<tr><td class="lk">This book and its code</td><td><a href="https://{REPO}">{REPO}</a></td></tr>
<tr><td class="lk">Companion book</td><td><a href="https://{REPO}/blob/master/MW_Solver_Edition3.pdf">MW: A New Mathematical Solver (MW_Solver_Edition3.pdf)</a></td></tr>
<tr><td class="lk">The MW framework</td><td><a href="https://github.com/RahulModak74/MW_Geometric_Intelligence">github.com/RahulModak74/MW_Geometric_Intelligence</a></td></tr>
<tr><td class="lk">Quantum gravity with MW</td><td><a href="https://github.com/RahulModak74/QUANTUM_GRAVITY_WITH_MW">github.com/RahulModak74/QUANTUM_GRAVITY_WITH_MW</a></td></tr></table></div>
<div class="foot">Bayesian Cybersecurity Pvt Ltd, Thane · December 2026</div><div class="circle"></div></section>''')

# ---------------------------------------------------------------- the story in one page
B.append(f'''<section class="story"><h1 style="font-size:24pt;color:var(--blue)">The story in one page</h1>
<p class="big">In November 1915 Albert Einstein solved a 56-year-old mystery: why Mercury's orbit slowly swings around the Sun faster than Newton allows. His answer was General Relativity.</p>
<p>We asked a different question. <b>What if Einstein had never been born?</b> Could a computer, given only the data and the physics known before 1915, find his theory on its own?</p>
<p>We gave MW four numbers measured in 1895 and three rules everyone knew at the time. Nothing else. Here is what happened.</p>
{tiles(("4", "numbers from 1895: all the data MW saw"), ("6π", "Einstein's Mercury formula, pulled out of computed orbits, never typed in"), ("1 family", "of Einstein-like universes that all fit the 1915 sky"), ("1 survivor", "after the 1919 eclipse and the Cassini probe: Einstein"))}
<p><b>1 · MW found Einstein's formula.</b> It flew planets through thousands of possible universes and read the law straight off the orbits.</p>
<p><b>2 · Then the surprise.</b> MW did not find one theory. It found a whole <b>family</b> of them, a line of universes that all explain Mercury perfectly. Einstein's is one of them.</p>
<p><b>3 · MW knew which experiment would decide.</b> Measuring more planets would never pick a winner. Bending of starlight by the Sun would. That is exactly what Eddington measured in 1919.</p>
<p><b>4 · Family → one.</b> Feed in the 1919 eclipse and the 2003 Cassini space probe, and the family collapses. One universe survives. It is Einstein's.</p>
{quote("Mercury alone could never have picked Einstein. It picked a family with Einstein inside it, and pointed at the eclipse that would leave only him.")}
{quote("We did not discover this family: physicists found it decades after 1915. What MW did is rediscover how it would have been discovered from the data available in 1915, and we open-sourced the entire path so anyone can repeat it.")}
<p><b>Two books, one framework.</b> Our book <i>MW: A New Mathematical Solver</i> shows MW when the law is already known: batteries, radio, quantum systems, solved on ordinary CPUs. This book shows MW when the law is not known yet, and has to be found. Both are in this repository.</p>
</section>''')

# ---------------------------------------------------------------- chapters
B.append(part("PART 1", "The mystery", "A planet that would not behave, and a theory nobody had yet."))

B.append(ban("CHAPTER 1", "A planet that would not behave", "Mercury, Vulcan and 43 seconds of arc.") + f'''<div class="story">
<p>Every planet's orbit is an ellipse, and the ellipse itself slowly turns. Most of that turning is easy to explain: the other planets tug on each other. Newton's gravity, worked out with great care, accounts for almost all of it.</p>
<p>Almost. In 1859 the French astronomer Urbain Le Verrier found that Mercury's orbit turns a little too fast. The extra is tiny: about <b>43 arcseconds per century</b>. That is the width of a coin seen from 100 metres away, spread over a hundred years. But it was real, and Newton could not explain it.</p>
<p>Le Verrier had already discovered the planet Neptune by spotting its pull on Uranus. So he guessed the same trick again: a hidden planet close to the Sun. He even named it: <b>Vulcan</b>. Astronomers hunted for Vulcan for decades. It was never there.</p>
{tiles(("1859", "Le Verrier finds Mercury's extra swing"), ("43″", "extra swing per century that Newton cannot explain"), ("0", "Vulcans ever found"), ("1915", "Einstein explains it with curved space and time"))}
<p>In 1895 the American astronomer Simon Newcomb measured the extra swing for all four inner planets: Mercury, Venus, Earth and Mars. Twenty years later Einstein printed Newcomb's table in his famous paper of 18 November 1915. <b>Those four numbers are the only data MW gets.</b></p>
{fig("fig/residuals.png", "Newcomb's 1895 numbers against the family MW found (Chapter 6). Mercury, Venus and Earth fit. Mars is a little off. Chapter 7 explains why that is a clue, not a problem.", 70)}
</div></section>''')

B.append(ban("CHAPTER 2", "What if Einstein had never been born?", "The challenge we set MW.") + f'''<div class="story">
<p>Einstein did not get there in one leap. In 1913 he published a first version of his theory, with Marcel Grossmann. That year he and his friend Michele Besso worked out its prediction for Mercury: about <b>18 arcseconds</b>, well short of 43. Meanwhile the Finnish physicist Gunnar Nordström had a rival theory of gravity, which predicted Mercury's orbit would swing the <i>wrong way</i>. Physics in those years was a crowd of candidate theories, and the data was slowly thinning the crowd.</p>
<p>So here is our challenge. Take a computer back to 1915. Give it only:</p>
<ul><li>the four numbers Newcomb measured,</li><li>the rules of physics everyone already knew,</li><li>and no General Relativity at all.</li></ul>
<p>Then ask: <b>which laws of gravity does the sky allow?</b></p>
{quote("Not 'fit Einstein's formula to the data.' Rather: start from nothing Einstein-shaped, and see what the sky says.")}
<p>The computer is MW, the Modak–Walawalkar framework. MW does physics differently. Instead of starting from equations, it starts from the rules you trust, written as Bayesian beliefs, and learns the shape of everything those rules allow. Then it lets the data speak. (How MW does this for laws we already know, from batteries to radio, is the subject of our companion book, <i>MW: A New Mathematical Solver</i>.)</p>
</div></section>''')

B.append(part("PART 2", "The rediscovery", "Two dials, thousands of universes, and one formula that falls out."))

B.append(ban("CHAPTER 3", "What the world knew in 1915", "Three rules and two unknown dials.") + f'''<div class="story">
<p>MW needs to know what everyone already knew before Einstein's breakthrough. Three things:</p>
{tiles(("Rule 1", "Everything falls the same way. Eötvös showed it in Budapest to 1 part in 100 million. So gravity can be treated as a shape that everything follows."), ("Rule 2", "Light speed is the same for everyone (Michelson–Morley 1887, Einstein 1905). Far from the Sun, space is flat."), ("Rule 3", "Close enough to Newton: planets obey his inverse-square law to first approximation."))}
<p>These three rules pin down gravity around the Sun almost completely. Almost. They leave <b>two dials</b> that nobody in 1915 knew how to set:</p>
<p class="eq">γ: how much the Sun bends space<br>β: how much gravity feeds on itself</p>
<p>Every setting of the two dials is a different universe with a different law of gravity. Einstein's universe is one setting: both dials at 1. Nordström's is another: γ = −1, β = ½. Newton's is yet another. MW gets a huge range of settings to choose from, with no hint which one is special.</p>
{dev("The three rules fix the geometry around the Sun to ds² = −(1 − 2U + 2βU²)c²dt² + (1 + 2γU)(dr² + r²dΩ²), with U = GM/(c²r). In the jargon: γ and β are the PPN parameters. Priors: γ uniform on [−2, 3], β uniform on [−3, 4].")}
{good("THINK OF IT LIKE THIS", "A mixing desk with two knobs. Every position of the knobs plays a different universe. MW listens to all of them and asks which ones sound like the real sky.")}
</div></section>''')

B.append(ban("CHAPTER 4", "MW flies the planets", "Einstein's formula falls out of the orbits.") + f'''<div class="story">
<p>For 600 different universes, MW computes exactly how a planet moves around the Sun, step by step through curved space and time. It also fires rays of light past the Sun in each one. No formula for Mercury is given anywhere. The computer just flies the planets.</p>
<p>Then MW looks at the results and asks: what simple rule do all these orbits obey? Out pops a formula. Turn both dials to Einstein's setting, and it becomes <b>exactly Einstein's famous 1915 formula for Mercury</b>, the one that gives 43 arcseconds. MW never knew it. It pulled it out of the orbits.</p>
{fig("fig/readout.png", "Left: Mercury's extra swing, computed by flying planets through 150 universes MW had never seen, lands right on the formula. Right: the same for starlight bending past the Sun.")}
<p>For light, a second formula falls out: starlight bending depends on the first dial only. Keep that in mind. It is going to matter enormously.</p>
{dev("Read-out from the solver data (least squares on 1, γ, β, γ², β², γβ, e², 1/a; all other terms come out zero): perihelion shift per orbit = (2 + 2γ − β)/3 × 6πGM/(c²a(1−e²)); light bending = (1 + γ)/2 × 4GM/(c²r₀). With γ = β = 1 these are Einstein's 6πGM/(c²a(1−e²)) and 4GM/(c²r₀). Solver: exact geodesics, 60-digit mpmath, solver.py. Surrogate manifold: small neural net on 480 runs, held-out error 0.4% of Mercury.")}
{tiles(("42.98″", "per century: MW's Mercury in Einstein's universe (observed: about 43″)"), ("1.75″", "starlight bending at the Sun's edge in Einstein's universe"), ("−7.2″", "Mercury in Nordström's universe: swinging backwards"))}
</div></section>''')

B.append(ban("CHAPTER 5", "The big surprise: a family, not a winner", "The 1915 sky allows a whole line of universes.") + f'''<div class="story">
<p>Now MW does the real job. It takes Newcomb's four numbers and weighs every universe: how well does each one explain what astronomers actually saw?</p>
<p>The answer is not a single point. It is a <b>line</b>: a thin ridge of universes stretching right across the map, all explaining Mercury equally well. Einstein's universe sits on that line. So do many others.</p>
{fig("fig/family_to_one.png", "Left: what the 1915 sky allows. A whole family of universes (grey ridge), with Einstein's (star) on it and Nordström's (cross) far away. Middle and right: what happens later (Chapter 8).")}
<p>Why a line? Because every planet's swing depends on just one <b>combination</b> of the two dials. Turn one dial up and the other up twice as much, and Mercury cannot tell the difference. Neither can Venus, Earth or Mars. The sky of 1915 measured one number about gravity, not two.</p>
{tiles(("1", "combination of the dials the 1915 sky can measure"), ("∞", "universes along the line that fit it"), ("Out", "Nordström and Newton: ruled out"))}
{quote("A detective with a line of suspects who all have the same alibi. The alibi is solid. It just can't tell them apart.")}
{dev("Posterior (Pyro NUTS, 4,000 samples, Newcomb's four values with quoted errors): 2γ − β = 0.89 [0.61, 1.17] at 95%; corr(γ, β) = 0.997; γ alone [−0.95, 2.34]. Einstein's 2γ − β = 1 is inside. Nordström's perihelion factor −1/6 is about 23σ out.")}
</div></section>''')

B.append(ban("CHAPTER 6", "The family has a name", "A whole family of Einstein-like equations, with Einstein's as one member.") + f'''<div class="story">
<p>Each universe on the line is not just a pair of dial settings. It can be written as a full set of <b>field equations</b>, the master laws that say how matter bends space and time, just as Einstein's equations do.</p>
<p>The universes on the line belong to one family: <b>Einstein's gravity plus one extra, invisible field</b> that gently grips matter. The grip has two settings, and MW's line turns into one simple rule linking them. Every pair of settings that obeys the rule is a different law of gravity, and every one of them explains Mercury, Venus, Earth and Mars.</p>
<p>Now slide the grip down to zero. The extra field vanishes, and what is left is <b>exactly Einstein's General Relativity</b>. Einstein is not the only answer to the 1915 sky. He is one member of a family, the one at the end of the line.</p>
{quote("We did not discover this family: physicists found it decades after 1915. What MW did is rediscover how it would have been discovered from the data available in 1915, and we open-sourced the entire path so anyone can repeat it.")}
{fig("fig/field_family.png", "Every universe MW found in the 1915 data (grey dots) lands on one curve: a family of Einstein-like equations. At the far left, the extra field switches off and the curve becomes Einstein's equations.")}
<p>There is a twist that makes this even sharper. A famous mathematical theorem says that gravity built from the shape of space-time alone can only be Einstein's. So any rival must bring in a new ingredient, and MW's family shows exactly what that ingredient must look like. A theorist hunting for an alternative to Einstein would know where to dig, from four numbers measured in 1895.</p>
{dev("The family: scalar–tensor theories (Damour–Esposito-Farèse), G_μν = 2∂_μφ∂_νφ − g_μν(∂φ)² + 8πG T*_μν, matter coupled to A²(φ)g with A = exp(α₀φ + ½β₀φ²). Then γ − 1 = −2α₀²/(1 + α₀²) and β − 1 = β₀α₀²/(2(1 + α₀²)²). On the ridge 2γ − β = 1 this gives β₀ = −8(1 + α₀²); α₀ = 0 is General Relativity. Posterior: β₀ / [−8(1 + α₀²)] = 0.94 [−0.11, 1.16]. Historically: Brans–Dicke (1961) and Damour–Esposito-Farèse (1992). The theorem is Lovelock (1971): in 4D, second-order metric-only field equations are Einstein's plus Λ.")}
</div></section>''')

B.append(ban("CHAPTER 7", "The Mars clue", "Not every anomaly is new physics.") + f'''<div class="story">
<p>Mars came out a little off: almost two error bars away from the family. Is that new physics?</p>
<p>MW says no, and here is why. Every universe in the family stretches all four planets by the same factor. So if Mars disagrees with the others, <b>no</b> law of gravity in the family can fix it. The cause must be something else: Newcomb's model of Mars, the masses of the planets around it, or the measurement itself. Modern measurements of Mars agree with Einstein.</p>
{tiles(("Mercury", "off from Newton: explained by the family → new gravity"), ("Mars", "off from the family: no gravity can explain it → look at the data"))}
<p>History had both kinds. Le Verrier treated Mercury like a missing-planet problem and invented Vulcan. The real answer was new gravity. MW sorts the two automatically, because it checks each oddity against the whole family, not against one guess.</p>
</div></section>''')

B.append(part("PART 3", "From a family to one", "The experiment that cracks the case, and the universe that survives."))

pd = R["predicted_deflection_pre1915"]; h1, h2 = list(R["holdout_updates"].values())
B.append(ban("CHAPTER 8", "Which experiment cracks the case?", "MW points at the eclipse.") + f'''<div class="story">
<p>A family is not the end. It is a map of what to do next. MW asks every universe in the family: what would you predict for each experiment we could run?</p>
<p>More planets? Useless. Every universe agrees on every planet. You could measure Mercury forever and never pick a winner.</p>
<p>Starlight bending past the Sun? Here the universes disagree wildly. Remember: light depends only on the first dial, and that dial runs right along the family. MW's prediction from the 1915 data: <b>anywhere from 0 to 2.9 arcseconds</b>. Measure it, and most of the family dies.</p>
{fig("fig/deciding.png", "Grey: what MW expected in 1915, a huge spread, because the family disagrees. Red: what the 1919 eclipse expeditions actually measured. Gold: the family after the eclipse.")}
<p>That is exactly the experiment history chased. In August 1914 the German astronomer Erwin Freundlich travelled to Crimea to photograph a solar eclipse and measure starlight bending. The First World War broke out, he was arrested, and the measurement was lost. It took until 29 May 1919, when Arthur Eddington's expeditions photographed stars around the darkened Sun from Sobral in Brazil and the island of Príncipe off Africa.</p>
{quote("Give MW the 1915 sky, and it tells you to go and photograph an eclipse.")}
</div></section>''')

B.append(ban("CHAPTER 9", "One survivor", "1919, then Cassini: the family collapses to Einstein.") + f'''<div class="story">
<p>Now we let MW see the newer data, one step at a time. Nothing else changes; it just learns more.</p>
{tiles(("1915", f"A whole family. Starlight bending: anywhere from {pd[0]:.1f}″ to {pd[2]:.1f}″"), ("1919", f"The eclipse: the family shrinks to a short stretch around Einstein. Bending {h1['deflection'][1]:.2f}″"), ("2003", "Cassini, radio signals grazing the Sun: the space-bending dial pinned to Einstein's value to 0.002%. One survivor"))}
<p>The eclipse sets the first dial. The 1915 sky had already measured the combination, so the second dial follows. What is left is one universe, sitting right on Einstein's.</p>
{dev(f"After 1919 (Sobral 1.98 ± 0.12″, Príncipe 1.61 ± 0.30″): γ = {h1['gamma'][1]:.2f} [{h1['gamma'][0]:.2f}, {h1['gamma'][2]:.2f}]. After Cassini (γ − 1 = (2.1 ± 2.3) × 10⁻⁵): γ = {h2['gamma'][1]:.4f}, β = {h2['beta'][1]:.2f} [{h2['beta'][0]:.2f}, {h2['beta'][2]:.2f}], Einstein's β = 1 inside. Neither dataset was used in the 1915 fit.")}
{fig("fig/family_to_one.png", "The whole story in three pictures. 1915: a family. 1919: the eclipse cuts it down. 2003: Cassini leaves one universe, Einstein's.")}
<p>This is the full rediscovery, end to end: <b>a mystery, a family of answers, the experiment that decides, and one survivor.</b> It is how real science moves, and MW did it from four numbers and three rules, on a laptop, in 40 minutes.</p>
</div></section>''')

B.append(part("PART 4", "Why it matters", "Most of science and engineering is a family problem."))

B.append(ban("CHAPTER 10", "Why the family is the real discovery", "A single answer can fool you. A family can't.") + f'''<div class="story">
<p>Most computer methods for finding laws from data hand you <b>one</b> equation. Give them the 1915 sky and they would pick one point on the line, maybe Einstein's, maybe not, and announce it with confidence. Nothing in the answer would warn you that a whole family fits just as well.</p>
<p>MW hands you the family. That turns out to be far more useful:</p>
{tiles(("Honest", "It shows what the data has settled and what it hasn't"), ("Next step", "It tells you which experiment to run next, and which are a waste of money"), ("Clues", "It sorts real discoveries (Mercury) from data problems (Mars)"), ("One", "As new data arrives, the family shrinks until one law is left"))}
{quote("Science has always moved from a family of theories to one theory, one experiment at a time. MW makes that journey visible, and fast.")}
<h2>Beyond Einstein</h2>
<p>The same move works anywhere the law is only partly known and experiments are expensive:</p>
<p><b>New batteries.</b> For a new chemistry, nobody yet knows exactly how it ages. MW can find the family of ageing laws that fit the first weeks of testing, and say which test splits the family, before months of lab time are spent.</p>
<p><b>Failures in the field.</b> When a machine misbehaves, several causes may fit the data. The family shows them all, and the measurement that tells them apart.</p>
<p><b>New materials, new physics.</b> Wherever scientists face a crowd of candidate theories, MW shows the family and the experiment that thins the crowd.</p>
</div></section>''')

B.append(ban("CHAPTER 11", "Try it yourself", "Open code, a laptop, 40 minutes.") + f'''<div class="story">
<p>Everything in this book is open source and reproducible. No supercomputer, no GPU, no physics PhD needed to run it.</p>
{dev("Clone, install, run. Every number in this book is printed by the run, and saved in results.json.", CODE)}
<p>You will watch MW fly the planets, pull out Einstein's formula, find the family, and collapse it to one survivor, with every number printed as it goes.</p>
{dev("Where the numbers come from: Newcomb's 1895 values as printed in A. Einstein, <i>Erklärung der Perihelbewegung des Merkur</i>, Prussian Academy, 18 November 1915 · The 1919 eclipse: Dyson, Eddington &amp; Davidson, Phil. Trans. R. Soc. A 220 (1920) · Cassini: Bertotti, Iess &amp; Tortora, Nature 425 (2003) · The family of field equations: Damour &amp; Esposito-Farèse (1992) · Lovelock's theorem: J. Math. Phys. 12 (1971) · The MW framework: Modak &amp; Walawalkar, Zenodo DOI 10.5281/zenodo.19304813.")}
<h2>Read next</h2>
<p><b><i>MW: A New Mathematical Solver</i></b> (MW_Solver_Edition3.pdf, in this repository). The other half of the story: when the law is known, MW learns the shape of every valid state once and answers in a blink on an ordinary CPU, from battery health in production to radio signals, quantum circuits and quantum gravity.</p>
{good("THE WHOLE BOOK IN ONE LINE", "Four numbers from 1895 gave MW a family of Einstein-like universes; MW pointed at the eclipse; the eclipse and Cassini left one survivor: Einstein.")}
</div></section>''')

BODY = re.sub(r"\bMW\b(?!\*)", "MW*", "".join(B))
html = f'<!doctype html><html><head><meta charset="utf-8"><title>{TITLE}</title><style>{css}</style></head><body>{BODY}</body></html>'
open("book.html", "w").write(html)
print("book.html", len(html))
