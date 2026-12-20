"""Builds the strings@iiserb site: one page per tab, shared header and footer.
Usage: python3 build.py <output-dir>"""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])

EVT = "363c04dbbf4c733199881d4e6c0885f7e31ead7fd3c9f3cde2c6b68d7d1e187a%40group.calendar.google.com"
ADD = {
    "evt": "https://calendar.google.com/calendar/u/0?cid=MzYzYzA0ZGJiZjRjNzMzMTk5ODgxZDRlNmMwODg1ZjdlMzFlYWQ3ZmQzYzlmM2NkZTJjNmI2OGQ3ZDFlMTg3YUBncm91cC5jYWxlbmRhci5nb29nbGUuY29t",
}

def embed(src, mode, title, tall=False):
    h = ' style="height:min(720px,80vh)"' if tall else ""
    return (f'<div class="frame"><iframe title="{title}" loading="lazy"{h} '
            f'src="https://calendar.google.com/calendar/embed?src={src}&amp;ctz=Asia%2FKolkata&amp;mode={mode}'
            f'&amp;showTitle=0&amp;showPrint=0&amp;showCalendars=0"></iframe></div>')

TABS = [
    ("index.html", "Home"),
    ("talks.html", "Talks"),
    ("research.html", "Research"),
    ("people.html", "People"),
    ("events.html", "Events"),
    ("join.html", "Join us"),
]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">')

def page(fname, title, desc, head, body, extra_head=""):
    nav = "\n".join(
        f'      <a href="{f}"{" aria-current=\"page\"" if f == fname else ""}>{label}</a>'
        for f, label in TABS)
    full_title = "strings@iiserb" if fname == "index.html" else f"{title} · strings@iiserb"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
{extra_head}{FONTS}
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html">strings@iiserb</a>
    <nav class="tabs" aria-label="Sections">
{nav}
    </nav>
  </div>
</header>
{head}
{body}
<footer>
  <div class="wrap">
    <span>strings@iiserb · Indian Institute of Science Education and Research Bhopal</span>
    <span>Group list: <a href="mailto:strings_iiserb@googlegroups.com">strings_iiserb@googlegroups.com</a></span>
  </div>
</footer>
<script>document.querySelector('.tabs [aria-current]')?.scrollIntoView({{inline:'center',block:'nearest'}})</script>
</body>
</html>
"""

def title_band(h1, lede):
    return f"""<section class="pagehead">
  <div class="wrap">
    <h1>{h1}</h1>
    <p>{lede}</p>
  </div>
</section>"""

STRINGS_SVG = """<svg viewBox="0 0 480 270" role="img" aria-label="Open strings vibrating in their first four modes between two branes">
      <rect x="34" y="18" width="6" height="234" rx="3" fill="#3a474b"/>
      <rect x="440" y="18" width="6" height="234" rx="3" fill="#3a474b"/>
      <g fill="none" stroke-linecap="round" stroke-width="3">
        <g stroke="#eef2f1" opacity=".22">
          <path d="M40 50 Q240 94 440 50"/>
          <path d="M40 110 Q140 146 240 110 Q340 74 440 110"/>
          <path d="M40 170 Q106.7 198 173.3 170 Q240 142 306.7 170 Q373.3 198 440 170"/>
          <path d="M40 230 Q90 254 140 230 Q190 206 240 230 Q290 254 340 230 Q390 206 440 230"/>
        </g>
        <path stroke="#f0a63a" d="M40 50 Q240 6 440 50"/>
        <path stroke="#eef2f1" d="M40 110 Q140 74 240 110 Q340 146 440 110"/>
        <path stroke="#eef2f1" d="M40 170 Q106.7 142 173.3 170 Q240 198 306.7 170 Q373.3 142 440 170"/>
        <path stroke="#eef2f1" d="M40 230 Q90 206 140 230 Q190 254 240 230 Q290 206 340 230 Q390 254 440 230"/>
      </g>
      <g fill="#eef2f1"><circle cx="40" cy="50" r="5"/><circle cx="440" cy="50" r="5"/><circle cx="40" cy="110" r="5"/><circle cx="440" cy="110" r="5"/><circle cx="40" cy="170" r="5"/><circle cx="440" cy="170" r="5"/><circle cx="40" cy="230" r="5"/><circle cx="440" cy="230" r="5"/></g>
    </svg>"""

RESEARCH = [
    ("Asymptotic symmetry and soft theorems",
     "The symmetries of gravity and gauge theories at the boundary of spacetime, and how they constrain the scattering of low-energy particles.",
     "Nabamita Banerjee, Surajit Biswas, Arpita Mitra, Tabasum Rahnuma, Arnab Rudra, Arnab Priya Saha"),
    ("JT gravity",
     "Jackiw–Teitelboim gravity, a two-dimensional model of quantum gravity that captures the physics near the horizon of nearly extremal black holes.",
     "Nabamita Banerjee, Kushal Chakraborty, Suvankar Dutta, Arnab Rudra, Muktajyoti Saha"),
    ("Hydrodynamics",
     "Fluid dynamics as the long-wavelength effective theory of interacting quantum systems, and its connections to gravity.",
     "Suvankar Dutta, Sanhita Parihar"),
]

# ---------- Home ----------
home_head = f"""<section class="hero">
  <div class="wrap">
    <div>
      <h1>String theory at IISER Bhopal</h1>
      <p>We work on quantum gravity, holography and quantum field theory, from asymptotic symmetries and soft theorems to JT gravity and hydrodynamics.</p>
      <div class="cta">
        <a class="btn solid" href="talks.html">Upcoming talks</a>
        <a class="btn" href="join.html">Join the group</a>
      </div>
    </div>
    {STRINGS_SVG}
  </div>
</section>"""
home_body = """<section class="band">
  <div class="wrap">
    <div class="grid tiles">
      <a class="tile" href="talks.html"><h2>Talks</h2><p>Seminars, journal clubs and lecture series, with time, venue, speaker and agenda.</p><span>See the calendar →</span></a>
      <a class="tile" href="research.html"><h2>Research</h2><p>Asymptotic symmetries and soft theorems, JT gravity, and hydrodynamics.</p><span>Our research →</span></a>
      <a class="tile" href="people.html"><h2>People</h2><p>Current and past members of the group, and our collaborators.</p><span>Meet the group →</span></a>
      <a class="tile" href="events.html"><h2>Events</h2><p>Coming up: lectures by Rajath Radhakrishnan (Oxford) on symmetries and anomalies of quantum lattice models, first week of January. Plus past schools, meetings and visits.</p><span>See the events →</span></a>
      <a class="tile" href="join.html"><h2>Join us</h2><p>BS-MS projects, PhD admissions and postdoctoral positions.</p><span>Opportunities →</span></a>
    </div>
  </div>
</section>"""

# ---------- Talks ----------
talks_body = f"""<section class="band">
  <div class="wrap split">
    <div>{embed(EVT, "AGENDA", "strings@iiserb talks calendar", tall=True)}</div>
    <div class="card">
      <h3>Never miss a talk</h3>
      <p>Add the talks calendar to your own Google Calendar and new talks appear there automatically.</p>
      <p><a class="add" href="{ADD['evt']}">Add talks to my calendar</a></p>
      <p class="who">Group members also get an email the day before every talk and again that morning.</p>
      <p class="who">Want to give a talk or visit the group? Write to <a href="mailto:strings_iiserb@googlegroups.com">strings_iiserb@googlegroups.com</a>.</p>
    </div>
  </div>
</section>"""

# ---------- Research ----------
research_body = """<section class="band">
  <div class="wrap">
    <div class="stack-cards">
""" + "\n".join(f"""      <article class="card wide"><h2>{t}</h2><p>{d}</p><p class="who"><b>People:</b> {w}</p></article>"""
                for t, d, w in RESEARCH) + """
    </div>
  </div>
</section>"""

# ---------- People ----------
people_body = """<section class="band">
  <div class="wrap">
    <h2 class="sec">Current members</h2>
    <div class="people stack">
      <div><h3>Faculty (3)</h3><p><a href="https://sites.google.com/view/nabamita-banerjee/">Nabamita Banerjee</a> <a class="insp" href="https://inspirehep.net/authors/1056020" title="INSPIRE-HEP profile">INSPIRE</a><br><a href="https://sites.google.com/view/suvankar-dutta">Suvankar Dutta</a> <a class="insp" href="https://inspirehep.net/authors/1032572" title="INSPIRE-HEP profile">INSPIRE</a><br><a href="https://sites.google.com/iiserb.ac.in/rudra/home">Arnab Rudra</a> <a class="insp" href="https://inspirehep.net/authors/1266380" title="INSPIRE-HEP profile">INSPIRE</a></p></div>
      <div><h3>PhD students (17)</h3><p>Nihit Agarwal<br>Prachiti Prasad Athalye <a class="insp" href="https://inspirehep.net/authors/2933253" title="INSPIRE-HEP profile">INSPIRE</a><br>Lakshita Bageja<br>Biswajit Bhowmick <a class="insp" href="https://inspirehep.net/authors/3222746" title="INSPIRE-HEP profile">INSPIRE</a><br>Koustubh Guha <a class="insp" href="https://inspirehep.net/authors/3201544" title="INSPIRE-HEP profile">INSPIRE</a><br>Aakash Kumar <a class="insp" href="https://inspirehep.net/authors/2760707" title="INSPIRE-HEP profile">INSPIRE</a><br>Akshay Kumar<br>Narendra Kumar<br>Soumava Kundu <a class="insp" href="https://inspirehep.net/authors/3080226" title="INSPIRE-HEP profile">INSPIRE</a><br>Chiranjeeb Mahato<br>Shruti Menon <a class="insp" href="https://inspirehep.net/authors/2858586" title="INSPIRE-HEP profile">INSPIRE</a><br>Aniket Mukherjee<br>Debjoy Pujary<br>Umang Rawat<br>Rahul Shaw <a class="insp" href="https://inspirehep.net/authors/2911548" title="INSPIRE-HEP profile">INSPIRE</a><br>Jitesh Kumar Singh <a class="insp" href="https://inspirehep.net/authors/2926423" title="INSPIRE-HEP profile">INSPIRE</a><br>Manas Kumar Sinha</p></div>
    </div>
  </div>
</section>
<section class="band alt">
  <div class="wrap">
    <h2 class="sec">Past members</h2>
    <div class="people">
      <div><h3>Adjunct faculty</h3><p><a href="https://www.hri.res.in/~sen/">Ashoke Sen</a> <a class="insp" href="https://inspirehep.net/authors/989341" title="INSPIRE-HEP profile">INSPIRE</a><br>ICTS Bengaluru; adjunct to Physics, IISER Bhopal</p></div>
      <div><h3>Postdocs</h3><p><a href="https://inspirehep.net/authors/1771801">Arnab Priya Saha</a>, <a href="https://inspirehep.net/authors/1868999">Sudip Karan</a>, <a href="https://inspirehep.net/authors/1274579">Parikhit Dutta</a>, <a href="https://inspirehep.net/authors/1078082">Subhash Mahapatra</a>, <a href="https://inspirehep.net/authors/1064911">Dibakar Roychoudhury</a>, <a href="https://inspirehep.net/authors/1477963">Debanshu Mukherjee</a>, <a href="https://inspirehep.net/authors/1695603">Taniya Mandal</a>, <a href="https://inspirehep.net/authors/1317816">Arpita Mitra</a>, <a href="https://inspirehep.net/authors/1760355">Sourav Ballav</a></p></div>
      <div><h3>PhD and iPhD students</h3><p><a href="https://inspirehep.net/authors/2755347">Kushal Chakraborty</a>, <a href="https://inspirehep.net/authors/1925778">Sanhita Parihar</a>, <a href="https://inspirehep.net/authors/1942227">Surajit Biswas</a>, <a href="https://inspirehep.net/authors/1955844">Tabasum Rahnuma</a>, <a href="https://inspirehep.net/authors/2599775">Muktajyoti Saha</a>, <a href="https://inspirehep.net/authors/1987432">Gurmeet</a>, <a href="https://inspirehep.net/authors/1643744">Arghya Chattapadhyay</a> (MITP, South Africa), <a href="https://inspirehep.net/authors/1827008">Neetu</a>, <a href="https://inspirehep.net/authors/1703357">Arindam Bhattacharjee</a></p></div>
      <div><h3>BS-MS students</h3><p><a href="https://inspirehep.net/authors/2920633">Suthanth Srinivasan</a>, Suman Debnath, <a href="https://inspirehep.net/authors/1264732">Akas Jain</a>, Rahul, Charubala, Sachin, HareKrishna, Saurish Khandelwal, Parita Shah, Subhajit Dandapat, <a href="https://inspirehep.net/authors/2828680">Aadarsh Sing</a>, Utkarsh Tripathy, Akshay Bhagade, Kumar Tanay, <a href="https://inspirehep.net/authors/1899598">Mahesh KNB</a>, Sarvesh Upadhyay, <a href="https://inspirehep.net/authors/2700362">Shreyansh Agarwal</a>, Aditya Ojha, <a href="https://inspirehep.net/authors/3172810">Amey Yeole</a>, Gurleen Nanda, Rajeev Ranjan, Amogh Desai, <a href="https://inspirehep.net/authors/2676928">Ahaskar Karde</a>, Vinay Patil, Arindam Tarafdar, Soumyajit Chatterjee</p></div>
      <div><h3>Visitors</h3><p><a href="https://inspirehep.net/authors/1887134">Chandan Jana</a> (October 2021 – January 2022)</p></div>
    </div>
  </div>
</section>"""

# ---------- Events (Arnab, 19 Dec 2026: "Events", with Past events under it) ----------
events_body = """<section class="band">
  <div class="wrap">
    <h2 class="sec">Upcoming events</h2>
    <ul class="events upcoming">
      <li><span class="d">First week of Jan 2027</span><div><h3><a href="https://rajath-radhakrishnan.github.io">Rajath Radhakrishnan</a> (University of Oxford): Symmetries and anomalies of quantum lattice models</h3><p class="when"><b>Four lectures:</b> first week of January 2027, Department of Physics, IISER Bhopal. Days, times and venue to be announced. <a class="add" href="https://forms.gle/e9TEXwVa885TERv19">Register</a></p><p>What are the possible symmetries of a quantum system? In this lecture series, I will explore this question in the context of quantum lattice models, focusing on how locality places strong constraints on their symmetries. After discussing familiar invertible symmetries, I will introduce non-invertible symmetries and explain the constraints they impose on a system's dynamics. The goal is to present recent advances in generalised and non-invertible symmetries in the simplest setting possible.</p>
        <p class="outline"><b>Lectures:</b> 1. Overview of generalised symmetries. Symmetries and anomalies in quantum mechanics &middot; 2. Symmetries and anomalies of one-dimensional quantum lattice models &middot; 3. Non-invertible symmetries of one-dimensional quantum lattice models &middot; 4. Generalised anomaly and their dynamical consequences</p></div></li>
    </ul>
    <p class="muted">Seminars, journal clubs and lectures are also on the <a href="talks.html">Talks</a> page.</p>
    <h2 class="sec">Past events</h2>
    <ul class="events">
      <li><span class="d">21 Sep 2026</span><div><h3>Semanti Dutta (S.N. Bose National Centre for Basic Sciences, Kolkata): Semi-classical entanglement entropy for the excited states in AdS<sub>3</sub></h3><p class="when"><b>One talk:</b> Monday 21 September 2026, 11:00 am, AB1 conference room</p><p>We compute the vacuum subtracted semi-classical entanglement entropy of the low lying excited states in the bulk AdS<sub>3</sub>, for the minimally coupled free scalar and vector theories, in the short distance approximation. This involves the computation of the perturbed minimal area and the bulk entanglement entropy up to the sub-leading order. We find that the entanglement entropy for the global descendants and various superposed states scale w.r.t the primary state counterpart, manifesting the Virasoro symmetry. For the vectors in the massive Chern-Simons theory, we show that on taking the massless limit at the end, we can reproduce the same for the states excited by a U(1) current at the boundary CFT.</p><p class="outline">Further, we compute the quantum corrected entanglement entropy for the coherent state in the bulk, which exhibits the signatures of the dynamical phases. All the above bulk computations are reproducible in the large c boundary CFT using the Replica trick and serve as a non-trivial check of the Faulkner-Lewkowycz-Maldacena (FLM) conjecture.</p><p class="outline"><b>Papers:</b> <a href="https://doi.org/10.1007/JHEP10(2024)189">JHEP 10 (2024) 189</a>, with B.G. Choudhury, J.R. David and J. Mukherjee · <a href="https://doi.org/10.1007/JHEP06(2026)280">JHEP 06 (2026) 280</a>, with R. Bhat and J.R. David · <a href="https://arxiv.org/abs/2606.17625">arXiv:2606.17625</a>, with P. Dey and B. Ezhuthachan</p></div></li>
      <li><span class="d">25 Aug 2026</span><div><h3>Prashanth Raman (Max Planck Institute for Physics, Germany): Hidden positivity structures in quantum field theory: from geometry to numerical bootstrap</h3><p class="when"><b>One talk:</b> Tuesday 25 August 2026, 11:00 am, AB2-404</p><p>Positivity lies at the heart of quantum field theory, underpinning familiar principles such as unitarity, causality, and analyticity. At the same time, many of its fundamental observables exhibit remarkable mathematical structures whose mathematical origin is only beginning to be understood. In this talk, I will discuss a new class of hidden positivity structures that emerge in a surprisingly broad range of quantum field theory observables.</p><p class="outline">These ideas were originally inspired by recent developments in scattering amplitudes and positive geometry, which suggested that unexpectedly simple mathematical structures might underlie even highly complicated quantum field theory observables. I will show how these remarkably simple positivity constraints arise naturally for scalar Feynman integrals and present evidence that they extend far beyond this setting, appearing in scattering amplitudes, effective field theories, cosmological correlators, and several other quantum field theory observables.</p><p class="outline">Finally, I will discuss how these positivity properties can be exploited to develop new bootstrap constraints and construct efficient methods for the numerical evaluation of multi-loop Feynman integrals. Together, these developments illustrate how unexpectedly simple mathematical structures can emerge from some of the most complicated quantities encountered in quantum field theory and hint at a common mathematical language linking seemingly disparate areas, from effective field theories and scattering amplitudes to Feynman integrals and cosmological correlators.</p></div></li>
      <li><span class="d">4–5 Aug 2026</span><div><h3>Amit Suthar (TIFR): Scattering amplitudes with the Möbius strip</h3><p class="when"><b>Two talks:</b> Tuesday 4 and Wednesday 5 August 2026, 11:00 am – 12:30 pm, AB1-108</p><p>The scattering amplitudes for colored scalars can be calculated using the so-called curve integral formula, relying on simple combinatorics. It introduces a set of global Schwinger parameters for all Feynman diagrams, inspired by the string worldsheet moduli space, that contribute to an amplitude. I'll start by explaining the motivation from the positive geometry and the basics of the curve integral formula. I'll discuss how to extend this construction to non-orientable surfaces. As a check, we take a string amplitude with the Möbius strip topology and take its field theory limit to obtain the same Feynman diagrams as in the corresponding curve integral.</p></div></li>
      <li><span class="d">11–20 Jan 2026</span><div><h3><a href="https://aws2025.com">20th Asian Winter School on Strings, Particles and Cosmology</a></h3><p>Hosted at IISER Bhopal with support from the Murty Trust, and organised locally by Nabamita Banerjee, Suvankar Dutta, Arnab Rudra and Rahul Shaw with Raghu Mahajan (ICTS-TIFR). Eight lecture courses on black holes and chaos, holography, scattering amplitudes, cosmological correlators and black hole information, by Simon Caron-Huot, Yiming Chen, Shota Komatsu, Shiraz Minwalla, Enrico Pajer, Shruti Paranjape, Julio Parra-Martinez and Renato Renner. Colloquia by Amol Dighe, Cristhian Garcia-Quintero, Aninda Sinha and Ashoke Sen, plus public talks at IISER Bhopal and the Regional Science Centre, Bhopal.</p></div></li>
      <li><span class="d">15–19 Dec 2025</span><div><h3><a href="https://inspirehep.net/authors/1780620">Suman Kundu</a> (SISSA, Trieste): A string theory for 2D QCD</h3><p class="when"><b>Three lectures:</b> Tuesday 16, Wednesday 17 and Thursday 18 December 2025, 11:00 am – 12:30 pm, AB1-108</p><p>Two-dimensional gauge theories with charged matter fields are useful toy models for studying gauge theory dynamics, particularly for examining the duality of large N gauge theories to perturbative string theories. A useful starting point for such studies is pure Yang-Mills theory, which is exactly solvable. Its 1/N expansion was interpreted as a string theory by Gross and Taylor, but they did not provide a worldsheet action for this string theory, and such an action is useful for coupling it to matter fields. The chiral sector of the Yang-Mills theory can be written as a sum over holomorphic maps and has useful worldsheet descriptions, but the full theory includes more general extremal-area maps; a formal worldsheet action including all these maps in a “topological rigid string theory” was written by Hořava many years ago, but various subtleties arise when trying to use it for computations. In this talk, we will construct a Polyakov-like generalisation of Hořava’s worldsheet action that is well-defined, and we will show how it reproduces the free limit of the Yang-Mills theory, both by formal arguments and by explicitly computing its partition function in several cases. We will also discuss the generalisation of this string theory with boundaries, corresponding to Wilson loops, and mention possible ways to generalise it for the finite-coupling gauge theory.</p></div></li>
      <li><span class="d">28–30 Jul 2025</span><div><h3>Kaustubh Singhi (ICTS, Bangalore): Aspects of black holes in AdS/CFT</h3><p class="when"><b>Three lectures:</b> Monday 28, Tuesday 29 and Wednesday 30 July 2025, 3:00–4:30 pm, AB1-108</p><p>Black Holes in AdS spacetimes provide a rich arena for making predictions about holographic CFTs. We will focus on two facets of the black holes — interior/geometrical structure and thermodynamic properties.</p><p class="outline"><b>Lecture 1:</b> We can ask how the correspondence encodes geometrical information of AdS spacetimes in the boundary CFT theory. This is hard to answer in all generality but progress has been made for specific quantities. I will talk about my paper <a href="https://arxiv.org/abs/2406.08553">arXiv:2406.08553</a> and some related works which argue that thermal CFT correlators do contain geometrical signatures of the black hole singularity.</p><p class="outline"><b>Lectures 2 and 3:</b> It is known for some time now that black holes admit a thermodynamic description. A Euclidean path integral approach due to Gibbons and Hawking also allows for a statistical description of black hole thermodynamics. We will revisit this for black holes in AdS spacetime and derive "well established" results in the literature. In the process, we will encounter certain subtleties in the calculation that have not been given much attention in the past, but can modify our understanding. These subtleties have to do with complex saddles of the path integral. We'll show that there is a possibility that these saddles, if relevant, can mess up our basic expectations of low temperature CFT physics. We will use some modern tools from analysis to show that this does not happen, thus bridging certain gaps in the literature.</p><p class="outline">If time permits we can also discuss a more general way to think about complex spacetimes. We can derive the Kontsevich-Segal allowability criterion for complex metrics and see what it says about the complex saddles contributing to the Euclidean path integral.</p></div></li>
      <li><span class="d">18–20 Mar 2025</span><div><h3>Abhishodh Prakash (HRI): Charting topology of phase diagrams and field theories</h3><p class="when"><b>Three lectures</b> (board talks, 1.5 hours each)<b>:</b> Tuesday 18 March 2025, 2:00–3:30 pm, L4 (LHC); Wednesday 19 March 2025, 3:00–4:30 pm, AB1-A2 classroom; Thursday 20 March 2025, 2:00–3:30 pm, L2 (LHC)</p><p>Phase diagrams have been a central object of study in various fields. Two components have received overwhelming attention: phases of matter and transitions between them. However, other robust features appear mysterious. For instance, terminating critical surfaces such as the one separating liquids and gases. In these lectures, I will argue that such features are a consequence of the non-trivial topology within a single phase of matter and signal the presence of structures such as non-contractible loops in parameter space. I will use a combination of microscopic models, continuum (field theory) formulations and mathematics which give complementary insights.</p><p class="outline"><b>Talk 1</b> (Introduction and demonstration using a 1+1 d example): After a brief overview of how to think about phase diagrams in terms of renormalization group flows, I will demonstrate non-trivial topological features of a single phase using an exactly solvable model of spinless fermions on a lattice. I will analyze this model in great detail using microscopic techniques (band theory), mapping to a Dirac field theory and a second mapping to a dual bosonic field theory.</p><p class="outline"><b>Talk 2</b> (Higher Berry, charge pumps and more): I will begin by reviewing why closing a spectral gap for quantum mechanical systems needs tuning exactly three parameters. I will connect this to the notion of Berry's phase and Chern number. I will next generalize this to higher dimensions where the notion of higher Berry phase and higher Chern number will prove that closing the gap for one-dimensional bosonic models needs only tuning four parameters. These results probe the non-trivial topology of the space of theories. I will show that introducing fermions and symmetries make the situation richer. We will use matrix product states and continuum formulations to arrive at these conclusions.</p><p class="outline"><b>Talk 3:</b> Depending on preference and feedback.</p></div></li>
      <li><span class="d">24 Jan 2025</span><div><h3>Godwin Martin (ICTS): An exterior field theory for Hawking radiation</h3><p class="when"><b>One talk</b> (blackboard)<b>:</b> Friday 24 January 2025, 12 pm, LHC room L2</p><p>How should one understand the physics of field theories living around a black hole? We know since Einstein that black holes suck in everything that is thrown at them (dissipation into the black hole). But since Hawking, we also know that black holes radiate (Hawking fluctuations of the black hole). Can one set up a field-theoretic description in the exterior of a black hole accounting for both these effects? I will present an affirmative answer to this question (in a simple setup) and try to explain how the black hole modifies the Feynman rules of the field theory outside.</p><p class="outline"><b>Papers:</b> <a href="https://arxiv.org/abs/2403.10654">arXiv:2403.10654</a>, <a href="https://arxiv.org/abs/2403.10604">arXiv:2403.10604</a></p></div></li>
      <li><span class="d">18–20 Nov 2022</span><div><h3>Regional Strings Meet, Bhopal</h3><p>Three days of talks and discussion at IISER Bhopal.</p></div></li>
      <li><span class="d">Nov 2022</span><div><h3>Sudipta Sarkar (IIT Gandhinagar): Light rings of stationary spacetimes</h3><p class="when"><b>Two talks and a colloquium:</b> a week-long visit in November 2022; the colloquium was on Friday 4 November 2022, 4 pm</p><p>Two scientific talks, “Light rings of stationary spacetimes” (Parts I and II; <a href="https://arxiv.org/abs/2107.07370">arXiv:2107.07370</a>), and the colloquium “Towards Relativity: Einstein and His Compass”.</p></div></li>
      <li><span class="d">Lecture series</span><div><h3>Sudipta Sarkar (IIT Gandhinagar): Black hole mechanics</h3><p class="when"><b>Five lectures</b> (about 1.5 hours each)</p><p>Lectures on black hole mechanics and thermodynamics.</p></div></li>
      <li><span class="d">Lecture series</span><div><h3>Chandan Jana (MITP, South Africa): Schwinger–Keldysh formalism</h3><p class="when"><b>Three lectures</b></p><p>The path integral on the closed time contour, propagators and the Keldysh basis, and unitary effective field theories.</p></div></li>
      <li><span class="d">Lecture series</span><div><h3>Abhishodh Prakash (ICTS-TIFR, Bangalore): The Haldane chain and SPT phases</h3><p class="when"><b>Five lectures</b></p><p class="outline"><b>Lecture 1: All about the Haldane chain.</b> I will start with a spin chain model with two phases- the trivial and Haldane phase. After briefly describing essential properties of both phases and the critical theory, I will focus deep inside the Haldane phase and demonstrate the nature of robust boundary modes. I will then switch to a continuum description and recast the same results in this language. The non-trivial nature of the bulk is seen to arise in the form of a topological term and the anomalous nature of the boundary is seen to arise in the form of a WZW term. I will end by emphasizing how bulk TQFTs and boundary anomalies are a repeating theme in this whole story. <span class="refs">References: <a href="https://arxiv.org/abs/1708.07192">arXiv:1708.07192</a>, <a href="https://mcgreevy.physics.ucsd.edu/talks/jm-SPT-FRIDAY.pdf">McGreevy, SPT talk</a>.</span></p><p class="outline"><b>Lecture 2: Bosonic fixed-point models I- Hamiltonians.</b> I will place the Haldane phase within a classification scheme involving projective representations. The classification of projective representations and thus 1+1 dim bosonic SPT phases can be shown to be related to the second group cohomology which I will define. This naturally leads to a conjecture that higher dimensional SPT phases are related to higher group cohomology groups which I will define. This conjecture can be proven by constructing an exactly solvable fixed-point lattice commuting-projector Hamiltonian for each phase using group cohomology data for which I will give the prescription. The anomalous nature of the boundary can also be understood via a 'descent procedure' that generalizes projective representations of 1+1 d. <span class="refs">References: <a href="https://arxiv.org/abs/1106.4772">arXiv:1106.4772</a>, <a href="https://arxiv.org/abs/1409.5436">arXiv:1409.5436</a>.</span></p><p class="outline"><b>Lecture 3: Bosonic fixed-point models II- Path integrals.</b> I will revisit the group cohomology models from a space-time perspective and construct fixed point partition functions. In addition to recovering the various interesting properties of the previous talk, we can also easily see the effect of background gauge fields- the free energy obtained by evaluating the partition function evaluates to the Dijkgraaf-Witten TQFT. This `topological response' to background gauge fields is a hallmark of all invertible phases. I will describe that this is well-known in the case of integer-quantum-Hall states whose topological response is encoded in the free-energy being the Chern-Simons action. This will segue us into fermions. <span class="refs">References: <a href="https://physicslearning.colorado.edu/tasi/tasi_2019/tasi_2019.html">Max Metlitski, TASI 2019 lectures</a>.</span></p><p class="outline"><b>Lecture 4: Fermionic models and phases.</b> I will use the example at the end of the previous talk to start a discussion of fermionic invertible phases. I will describe Kitaev's majorana chain similar to how the Haldane chain was introduced - first via a Hamiltonian and then in the continuum. I will describe how, in the continuum, the partition function evaluates to the so-called Arf invariant and the boundary consists of a mod-2 anomaly that has received attention in various works recently. I will state how these generalize to well-known bulk topological invariants (such as the theta term in 3+1 d) and boundary anomalies (of gapless fermions, APS index theorem etc). <span class="refs">References: <a href="https://physicslearning.colorado.edu/tasi/tasi_2019/tasi_2019.html">Max Metlitski, TASI 2019 lectures</a>, <a href="https://arxiv.org/abs/1508.04715">arXiv:1508.04715</a>.</span></p><p class="outline"><b>Lecture 5: The grand scheme of things.</b> I will spend the first part of the lecture finishing any remaining material from the previous lecture. In the time remaining, using motivating examples, I will state the current understanding with regard to the classification of invertible phases- cobordism, generalized cohomology, spectral sequences etc. I will adjust the topics and amount of detail depending on the previous lectures and how they were received. <span class="refs">References: <a href="https://arxiv.org/abs/1906.02892">arXiv:1906.02892</a>, <a href="https://arxiv.org/abs/1712.07950">arXiv:1712.07950</a>.</span></p></div></li>
      <li><span class="d">Jan 2021</span><div><h3>Diksha Jain (ICTP–SISSA): Supersymmetric quantum mechanics</h3><p class="when"><b>Five lectures:</b> Monday 4, Thursday 7, Saturday 9, Tuesday 12 and Saturday 16 January 2021. <a class="add" href="https://www.youtube.com/watch?v=sCAF3re2iDE&amp;list=PL4I7jMAWK1C4CK3i3NO0kJmU9JvUjtTCa">Watch the lectures</a></p><p>The Witten index, supersymmetry breaking, the Lagrangian formulation and the Dirac operator in target space.</p><p class="outline"><b>Lectures:</b> 1. Monday 4 Jan: <a href="https://drive.google.com/file/d/12TIqoP_18KrW3rZBtx3n_6DB4TTFgi-t/view">notes</a>, <a href="https://www.youtube.com/watch?v=sCAF3re2iDE">video</a> · 2. Thursday 7 Jan: <a href="https://drive.google.com/file/d/1L-taxCiGQTWA9wXxJmbMnK5o19aS78WF/view">notes</a>, <a href="https://www.youtube.com/watch?v=umGDCLcW6ns">video</a> · 3. Saturday 9 Jan: <a href="https://drive.google.com/file/d/1_U3BMC2Tz8fw7hmOXikhBQmgK7SAb7AS/view">notes</a>, <a href="https://www.youtube.com/watch?v=eWI4cTGumTo">video</a> · 4. Tuesday 12 Jan: <a href="https://drive.google.com/file/d/1fGYm3S4Vh-EU936Fu-SWwdnU5CsZtkbG/view">notes</a>, <a href="https://www.youtube.com/watch?v=mG6BspTFdrU">video</a> · 5. Saturday 16 Jan: <a href="https://drive.google.com/file/d/1FrUeJzwUpYUr2y1-FSmQJtBt7a06xtdF/view">notes</a>, <a href="https://www.youtube.com/watch?v=z1VF6-Se3Dc">video</a></p></div></li>
    </ul>
  </div>
</section>"""

# ---------- Join us ----------
join_body = """<section class="band">
  <div class="wrap">
    <div class="grid">
      <div class="card"><h3>BS-MS projects</h3><p>Summer and winter projects for IISER students.</p><p><a class="add" href="https://docs.google.com/forms/d/e/1FAIpQLScGsstgjSSDpYrbZtl96baGbhh9P5HSmoEdY9FDKcvyNiZVFg/viewform">Apply for a project</a></p></div>
      <div class="card"><h3>PhD</h3><p>IISER Bhopal admits PhD students twice a year, in June–July and November–December. Apply through the institute, and write to us about your interests.</p></div>
      <div class="card"><h3>Postdocs</h3><p>We welcome postdoctoral applicants through fellowships such as the <a href="https://serbonline.in/SERB/npdf">ANRF (formerly SERB) National Postdoctoral Fellowship</a>. Send your CV and a research proposal to <a href="mailto:strings_iiserb@googlegroups.com">strings_iiserb@googlegroups.com</a>.</p></div>
    </div>
  </div>
</section>"""

PAGES = [
    ("index.html", "Home", "The string theory group at IISER Bhopal: people, research, talks and opportunities.", home_head, home_body),
    ("talks.html", "Talks", "Upcoming seminars, journal clubs and lecture series of strings@iiserb.",
     title_band("Talks", "Seminars, journal clubs and lecture series. Every listing gives the time, venue, speaker and agenda."), talks_body),
    ("research.html", "Research", "Research directions of the string theory group at IISER Bhopal.",
     title_band("Research", "Three of the directions the group is working on, and who works on them."), research_body),
    ("people.html", "People", "Faculty, postdocs and students of strings@iiserb.",
     title_band("People", "Current and past members of strings@iiserb."), people_body),
    ("events.html", "Events", "Schools, meetings, visits and lecture series hosted by strings@iiserb.",
     title_band("Events", "Schools, meetings, visits and lecture series hosted by the group."), events_body),
    ("join.html", "Join us", "Projects, PhD and postdoctoral opportunities with strings@iiserb.",
     title_band("Join us", "Students and postdocs interested in string theory, quantum gravity and quantum field theory are welcome to get in touch."), join_body),
]

for fname, title, desc, head, body in PAGES:
    (OUT / fname).write_text(page(fname, title, desc, head, body))
print("built", len(PAGES), "pages")
