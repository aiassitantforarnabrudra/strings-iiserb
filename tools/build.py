"""Builds the strings@iiserb site: one page per tab, shared header and footer.
Usage: python3 build.py <output-dir>"""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])

EVT = "363c04dbbf4c733199881d4e6c0885f7e31ead7fd3c9f3cde2c6b68d7d1e187a%40group.calendar.google.com"
TRV = "3cf472d03f552b172e82a460930ccc85dada90c7b7e0fdf81ebda7619b912982%40group.calendar.google.com"
TSK = "1a7330f33f5baf6c2c8ef485b05c3db219ba8d3862b452e5c565124f93d7063b%40group.calendar.google.com"
ADD = {
    "evt": "https://calendar.google.com/calendar/u/0?cid=MzYzYzA0ZGJiZjRjNzMzMTk5ODgxZDRlNmMwODg1ZjdlMzFlYWQ3ZmQzYzlmM2NkZTJjNmI2OGQ3ZDFlMTg3YUBncm91cC5jYWxlbmRhci5nb29nbGUuY29t",
    "trv": "https://calendar.google.com/calendar/u/0?cid=M2NmNDcyZDAzZjU1MmIxNzJlODJhNDYwOTMwY2NjODVkYWRhOTBjN2I3ZTBmZGY4MWViZGE3NjE5YjkxMjk4MkBncm91cC5jYWxlbmRhci5nb29nbGUuY29t",
    "tsk": "https://calendar.google.com/calendar/u/0?cid=MWE3MzMwZjMzZjViYWY2YzJjOGVmNDg1YjA1YzNkYjIxOWJhOGQzODYyYjQ1MmU1YzU2NTEyNGY5M2Q3MDYzYkBncm91cC5jYWxlbmRhci5nb29nbGUuY29t",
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
    ("events.html", "Past events"),
    ("join.html", "Join us"),
    ("how-we-work.html", "How we work"),
    ("group.html", "Members"),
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
      <a class="tile" href="events.html"><h2>Past events</h2><p>The Asian Winter School 2026, the Regional Strings Meet, visits and lecture series hosted by the group.</p><span>Look back →</span></a>
      <a class="tile" href="join.html"><h2>Join us</h2><p>BS-MS projects, PhD admissions and postdoctoral positions.</p><span>Opportunities →</span></a>
      <a class="tile" href="group.html"><h2>Members</h2><p>Group calendars for talks, travel and deadlines, and how to use our AI secretary.</p><span>Members' corner →</span></a>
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
    <div class="people">
      <div><h3>Faculty</h3><p><a href="https://sites.google.com/view/suvankar-dutta">Suvankar Dutta</a><br><a href="https://sites.google.com/view/nabamita-banerjee/">Nabamita Banerjee</a><br><a href="https://sites.google.com/iiserb.ac.in/rudra/home">Arnab Rudra</a></p></div>
      <div><h3>Regular collaborators</h3><p>From the Department of Mathematics, IISER Bhopal:<br>Ajit Bhand<br>Atreyee Bhattacharyya<br>Dheeraj Kulkarni</p></div>
      <div><h3>PhD and iPhD students</h3><p>Rahul Shaw, Aakash Kumar, Biswajit Bhowmick</p></div>
    </div>
  </div>
</section>
<section class="band alt">
  <div class="wrap">
    <h2 class="sec">Past members</h2>
    <div class="people">
      <div><h3>Adjunct faculty</h3><p><a href="https://www.hri.res.in/~sen/">Ashoke Sen</a><br>ICTS Bengaluru; adjunct to Physics, IISER Bhopal</p></div>
      <div><h3>Postdocs</h3><p>Arnab Priya Saha, Sudip Karan, Parikhit Dutta, Subhash Mahapatra, Dibakar Roychoudhury, Debanshu Mukherjee, Taniya Mandal, Arpita Mitra, Sourav Ballav</p></div>
      <div><h3>PhD and iPhD students</h3><p>Kushal Chakraborty, Sanhita Parihar, Surajit Biswas, Tabasum Rahnuma, Muktajyoti Saha, Gurmeet, Arghya Chattapadhyay (MITP, South Africa), Neetu, Arindam Bhattacharjee</p></div>
      <div><h3>BS-MS students</h3><p>Suthanth Srinivasan, Suman Debnath, Akas Jain, Rahul, Charubala, Sachin, HareKrishna, Saurish Khandelwal, Parita Shah, Subhajit Dandapat, Aadarsh Sing, Utkarsh Tripathy, Akshay Bhagade, Kumar Tanay, Mahesh KNB, Sarvesh Upadhyay, Shreyansh Agarwal, Aditya Ojha, Amey Yeole, Gurleen Nanda, Rajeev Ranjan, Amogh Desai, Ahaskar Karde, Vinay Patil, Arindam Tarafdar, Soumyajit Chatterjee</p></div>
      <div><h3>Visitors</h3><p>Chandan Jana (October 2021 – January 2022)</p></div>
    </div>
  </div>
</section>"""

# ---------- Past events ----------
events_body = """<section class="band">
  <div class="wrap">
    <ul class="events">
      <li><span class="d">11–20 Jan 2026</span><div><h3><a href="https://aws2025.com">20th Asian Winter School on Strings, Particles and Cosmology</a></h3><p>Hosted at IISER Bhopal with support from the Murty Trust, and organised locally by Nabamita Banerjee, Suvankar Dutta, Arnab Rudra and Rahul Shaw with Raghu Mahajan (ICTS-TIFR). Eight lecture courses on black holes and chaos, holography, scattering amplitudes, cosmological correlators and black hole information, by Simon Caron-Huot, Yiming Chen, Shota Komatsu, Shiraz Minwalla, Enrico Pajer, Shruti Paranjape, Julio Parra-Martinez and Renato Renner. Colloquia by Amol Dighe, Cristhian Garcia-Quintero, Aninda Sinha and Ashoke Sen, plus public talks at IISER Bhopal and the Regional Science Centre, Bhopal.</p></div></li>
      <li><span class="d">18–20 Nov 2022</span><div><h3>Regional Strings Meet, Bhopal</h3><p>Three days of talks and discussion at IISER Bhopal.</p></div></li>
      <li><span class="d">Nov 2022</span><div><h3>Visit of Sudipta Sarkar</h3><p>A week-long visit: two talks on light rings of stationary spacetimes (<a href="https://arxiv.org/abs/2107.07370">arXiv:2107.07370</a>), the colloquium “Towards Relativity: Einstein and His Compass” (4 Nov 2022, 4 pm), and lectures on black hole thermodynamics.</p></div></li>
      <li><span class="d">Lecture series</span><div><h3>Schwinger–Keldysh formalism</h3><p>The path integral on the closed time contour, propagators and the Keldysh basis, and unitary effective field theories.</p></div></li>
      <li><span class="d">Lecture series</span><div><h3>The Haldane chain and SPT phases</h3><p>Five lectures, from bosonic fixed-point models to Kitaev's Majorana chain and the classification of invertible phases.</p></div></li>
      <li><span class="d">Jan 2021</span><div><h3>Supersymmetric quantum mechanics, by Diksha Jain (ICTP–SISSA)</h3><p>Five lectures, 4–16 January 2021: the Witten index, supersymmetry breaking, the Lagrangian formulation and the Dirac operator in target space.</p></div></li>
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

# ---------- Members ----------
members_head = f"""<section class="pagehead">
  <div class="wrap">
    <h1>Members' corner</h1>
    <p>Talks, travel and deadlines for the group, kept up to date by PointlessClaude, Arnab Rudra's AI secretary. Travel and deadlines show only to members the calendars are shared with.</p>
    <div class="subtabs" role="tablist" aria-label="Calendars">
      <button role="tab" id="t-talks" aria-selected="true" aria-controls="p-talks">Talks &amp; journal clubs</button>
      <button role="tab" id="t-travel" aria-selected="false" aria-controls="p-travel">Who's away</button>
      <button role="tab" id="t-tasks" aria-selected="false" aria-controls="p-tasks">Deadlines</button>
    </div>
  </div>
</section>"""
members_body = f"""<main class="wrap">
  <div role="tabpanel" id="p-talks" aria-labelledby="t-talks">
    <div class="calhead"><div><h2>Talks &amp; journal clubs</h2><p>Time, venue, speaker and agenda for every talk.</p></div>
    <a class="add" href="{ADD['evt']}">Add to my Google Calendar</a></div>
    {embed(EVT, "AGENDA", "Talks and journal clubs calendar")}
  </div>
  <div role="tabpanel" id="p-travel" aria-labelledby="t-travel" hidden>
    <div class="calhead"><div><h2>Who's away</h2><p>Travel and time away from IISER Bhopal.</p></div>
    <a class="add" href="{ADD['trv']}">Add to my Google Calendar</a></div>
    {embed(TRV, "MONTH", "Travel calendar")}
  </div>
  <div role="tabpanel" id="p-tasks" aria-labelledby="t-tasks" hidden>
    <div class="calhead"><div><h2>Deadlines</h2><p>Open tasks sit on their due date.</p></div>
    <a class="add" href="{ADD['tsk']}">Add to my Google Calendar</a></div>
    {embed(TSK, "AGENDA", "Deadlines calendar")}
  </div>
  <p class="hint">Calendar empty or asking you to sign in? Sign in to Google with the account the calendar is shared with, or use "Add to my Google Calendar" and click "Request access".</p>
</main>

<section class="band alt" style="margin-top:40px">
  <div class="wrap">
    <h2 class="sec">How to use PointlessClaude</h2>
    <p class="lede">Write to <span class="mail">aiassitantforarnabrudra [at] gmail [dot] com</span>. Every email from the secretary is signed PointlessClaude and sent under Arnab Rudra's supervision. For anything the whole group should see, use <a href="mailto:strings_iiserb@googlegroups.com">strings_iiserb@googlegroups.com</a>.</p>
    <div class="grid">
      <div class="card"><h3>Travelling?</h3><p>Email your name, destination, dates and purpose. It goes on the travel calendar within a day, and you get a confirmation.</p></div>
      <div class="card"><h3>Got a task?</h3><ul><li>Arnab assigns it; you get an email and a calendar invite.</li><li>A reminder arrives two days before it's due.</li><li>Reply "done" in the same thread and it's ticked off.</li></ul></div>
      <div class="card"><h3>Talks</h3><p>A reminder goes to the group list the day before every talk and again that morning, with the time, venue, speaker and agenda.</p></div>
      <div class="card"><h3>Monday digest</h3><p>Each Monday morning you get your week on one page: your tasks, the week's talks and who's away.</p></div>
    </div>
  </div>
</section>

<script>
{{
const tabs=[...document.querySelectorAll('[role=tab]')];
function show(id){{
  tabs.forEach(t=>{{const on=t.id==="t-"+id;t.setAttribute('aria-selected',on);document.getElementById(t.getAttribute('aria-controls')).hidden=!on}});
  if(location.hash!=="#"+id)history.replaceState(null,"","#"+id);
}}
tabs.forEach(t=>t.addEventListener('click',()=>show(t.id.slice(2))));
document.querySelector('.subtabs').addEventListener('keydown',e=>{{
  if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;
  const i=tabs.findIndex(t=>t.getAttribute('aria-selected')==='true');
  const n=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];n.focus();show(n.id.slice(2));
}});
const h=location.hash.slice(1);if(["talks","travel","tasks"].includes(h))show(h);
}}
</script>"""

import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import howwework as HWW

hww_body = f"""<section class="band"><div class="wrap"><div class="grid hww">{HWW.cards(True)}</div>
<p class="hint" style="margin-top:22px">{HWW.foot(True)}</p></div></section>"""

PAGES = [
    ("index.html", "Home", "The string theory group at IISER Bhopal: people, research, talks and opportunities.", home_head, home_body),
    ("talks.html", "Talks", "Upcoming seminars, journal clubs and lecture series of strings@iiserb.",
     title_band("Talks", "Seminars, journal clubs and lecture series. Every listing gives the time, venue, speaker and agenda."), talks_body),
    ("research.html", "Research", "Research directions of the string theory group at IISER Bhopal.",
     title_band("Research", "Three of the directions the group is working on, and who works on them."), research_body),
    ("people.html", "People", "Faculty, postdocs and students of strings@iiserb.",
     title_band("People", "Current and past members of strings@iiserb."), people_body),
    ("events.html", "Past events", "Meetings, visits and lecture series hosted by strings@iiserb.",
     title_band("Past events", "Meetings, visits and lecture series hosted by the group."), events_body),
    ("join.html", "Join us", "Projects, PhD and postdoctoral opportunities with strings@iiserb.",
     title_band("Join us", "Students and postdocs interested in string theory, quantum gravity and quantum field theory are welcome to get in touch."), join_body),
    ("how-we-work.html", "How we work", "How the string theory group at IISER Bhopal works together: meetings, credit, integrity and wellbeing.",
     title_band("How we work", "A few things we agree on, so everyone knows what to expect."), hww_body),
    ("group.html", "Members", "Group calendars and secretary guide for members of strings@iiserb.", members_head, members_body),
]

for fname, title, desc, head, body in PAGES:
    extra = '<meta name="robots" content="noindex">\n' if fname == "group.html" else ""
    (OUT / fname).write_text(page(fname, title, desc, head, body, extra))
print("built", len(PAGES), "pages")
