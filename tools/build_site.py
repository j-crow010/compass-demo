"""Build the portfolio pages from one data file:  python tools/build_site.py

Writes index.html (home), about.html and projects/<slug>.html. The demos live in demos/
(and COMPASS at compass.html); this script never touches them.
"""
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "Jaiden Crow"
LINKEDIN = "https://www.linkedin.com/in/jaiden-crow"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@500&display=swap">')

PROJECTS = [
    dict(slug="compass", name="COMPASS", kind="Sales prospecting · Python", demo="../compass.html", demo_home="compass.html",
         line="Tells a sales rep which startups to call first, why now, and what to say.",
         problem="Reps selling security and IT tools to startups spend hours per account finding out whether a company is even worth a call: how big it is, what it runs on, whether it just raised money or started hiring for security. Most of that is public, but scattered.",
         built=[("Research in about 15 seconds", "Checks 26 free public sources per company: SEC filings, DNS records, job boards, news and breach records. Each finding links to its source."),
                ("A score you can check", "Scores every account out of 100 for what you sell, using playbooks. Every point is marked observed, inferred or unknown, and bad fits are filtered out with the reason shown."),
                ("New leads every morning", "Discover pulls startups from YC, new SEC funding filings and hiring posts, filters them and adds the best matches."),
                ("Who to contact and what to say", "A named buyer when public pages list one, and an opener built on the strongest verified signal. COMPASS drafts; the rep sends.")],
         shows=["Prospecting and account research the way an SDR or BDR does it, turned into a repeatable system",
                "Lead scoring with reasons a manager can audit, not a black box",
                "Judgment about trust: articles about the wrong company, directory pages and unverified claims are logged and never scored"],
         facts=[("Role", "Solo: product, data and code"), ("Built with", "Python, SQLite, free public APIs"), ("Proof", "48 accounts researched · 91 tests")],
         limits="It ranks who to call; it does not send anything. LinkedIn is links only: it never logs in, messages or scrapes."),
    dict(slug="studio-crew", name="Studio Crew", kind="AI agents · Claude Code", demo="../demos/studio-crew.html",
         line="Nine AI agents that take a video ad from one line of an idea to a launch-ready cut, with a person approving every step.",
         problem="Short-form video ads take a team: someone to spot the trend, write the brief, write versions, pick one, plan every shot, check every generated clip, edit and write the post. Generating clips costs money, so a bad script is expensive.",
         built=[("A crew of nine agents", "Trend scout, manager, writer, critic, visual director, clip checker, editor, captions and analytics. Each one is a Claude Code subagent with one job and its own instructions."),
                ("Four human stops", "Nothing moves past the brief, the version pick, the cost approval or posting without a person saying yes. The agents never log in or post."),
                ("Checks before money is spent", "A free prompt checker runs before any video credits; the clip checker grades every take and marks usable seconds."),
                ("It learns from picks", "Every version a person picks is logged, and a tuning pass researches better methods and tests them.")],
         shows=["Designing AI agents with clear jobs, handoffs and limits",
                "Keeping people in charge of the expensive and public decisions",
                "Marketing sense: hooks, sound-off readability, platform copy. The demo makes an ad for a made-up AI security company"],
         facts=[("Role", "Built the agents, tools and approval flow with a teammate"), ("Built with", "Claude Code subagents, Python, ffmpeg"), ("Demo", "Placeholder characters and client")],
         limits="The demo is a scripted run with placeholder examples. In the real program a person still generates the pictures, voices and clips."),
    dict(slug="market-lens", name="Market Lens", kind="Market research · Python", demo="../demos/market-lens.html",
         line="A research brief for one company at a time: sourced facts, a live chart, what changed, and congressional trades checked against the filings.",
         problem="Researching a stock means jumping between SEC filings, price charts, news and trade disclosures, and it is easy to mistake a rumour for a fact. Congressional trade data is public but messy and often misread.",
         built=[("Every claim has a source", "The research agent writes reasons for interest and caution from gathered evidence only. Each line shows its source, date and retrieval time."),
                ("Capitol Trail", "Imports disclosures from the Senate and House systems, scores them with stated rules, and a review agent checks each record against the original filing."),
                ("What changed since last time", "Compares two saved snapshots: new filings, headlines, disclosures and the price move."),
                ("Paper trading only", "Orders go only to a paper account with a confirm step. It never touches real money.")],
         shows=["Financial research and data literacy: filings, returns, volatility, ranges instead of made-up precision",
                "Building guardrails into AI: a headline that tries to give the app orders stays quoted as untrusted text",
                "Turning research into a deliverable: a real Excel workbook with formulas and a data-quality sheet"],
         facts=[("Role", "Solo"), ("Built with", "Python, FastAPI, SEC + Alpaca data"), ("Proof", "80 tests · Excel export")],
         limits="Research and learning only. It is not investment advice, and the demo uses a fictional company."),
    dict(slug="breakline", name="Breakline", kind="Real estate finance · TypeScript", demo="../demos/breakline.html",
         line="Finds the rent a property needs to break even, then checks every assumption behind it.",
         problem="Most rental calculators hide their assumptions and give one optimistic number. Buyers need to know what rent covers the costs, how a rate change moves cash flow, and which inputs are guesses.",
         built=[("The break line", "A chart of monthly cash flow at every rent, with the break-even rent marked and the gap to today's rent."),
                ("Every input labelled", "Each number is marked as entered, public data or an estimate to check, and unknowns stay unknown instead of turning into zeros."),
                ("Downside and house hack", "A downside case, a house-hack mode for living in one unit, and side-by-side comparison."),
                ("A real workbook", "Exports an Excel workbook with live formulas, checked in Excel, plus a shareable memo.")],
         shows=["Financial modelling: cash flow, cap rate, cash-on-cash, sensitivity to rates",
                "Product honesty: no fabricated listings, missing data shown as missing",
                "Cost control: paid data sources are off unless the user opts in"],
         facts=[("Role", "Solo"), ("Built with", "Next.js, TypeScript, Excel export"), ("Proof", "104 tests · public FRED and Census data")],
         limits="Sample properties in the demo are fictional. It is an analysis tool, not a listing site."),
    dict(slug="life-os", name="Life OS", kind="Personal dashboard · Next.js", demo="../demos/life-os.html",
         line="A daily dashboard for calendar, habits, goals, health, money and skills, with an assistant you talk to in plain words.",
         problem="Calendar, habit tracker, workout app, budget and notes all live in different places, so nothing tells you what matters today or whether you are on pace.",
         built=[("What's next, at a glance", "The next event with a countdown and a one-line read on the day."),
                ("Pace, not just totals", "Every goal and weekly tile compares progress with time used: green on pace, amber behind, red off."),
                ("One assistant", "Jarvis logs workouts, meals, spending and reminders from plain sentences, and only says it did something when a tool actually did it."),
                ("Patterns", "Analytics shows the best days of the week and which habits move together.")],
         shows=["Product design for daily use: one screen, the most important thing biggest",
                "Integrations: Google Calendar, Strava, and a local database",
                "Safe AI behaviour: the assistant never claims an action without a successful result"],
         facts=[("Role", "Solo, my own daily tool"), ("Built with", "Next.js, TypeScript, SQLite"), ("Demo", "A fictional person, sample data")],
         limits="The demo uses sample data for a fictional person; the real app runs on my own computer."),
]


def head(title, desc, depth=0):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0d0d0f">
{FONTS}
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>"""


def bar(active, depth=0):
    up = "../" * depth
    items = [("index.html#work", "Projects", "work"), ("about.html", "About", "about")]
    links = "".join(f'<a class="keep" href="{up}{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>' for h, t, k in items)
    return f"""<header class="bar"><div class="wrap"><a class="me" href="{up}index.html">Jaiden Crow<span>.</span></a>
<nav class="links" aria-label="Site">{links}<a class="cta" href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a></nav></div></header>"""


def foot(depth=0):
    up = "../" * depth
    return f"""<footer><div class="wrap"><span>© 2026 {NAME}. Demos use sample or placeholder data.</span>
<span><a href="{up}index.html#work">Projects</a> · <a href="{up}about.html">About</a> · <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a></span></div></footer>
</body></html>
"""


def home():
    feat, rest = PROJECTS[0], PROJECTS[1:]
    def card(p, cls=""):
        return f"""<a class="card {cls}" href="projects/{p['slug']}.html"><div class="shot"><img src="assets/shots/{p['slug']}.jpg" alt="{e(p['name'])} screenshot" loading="lazy" width="768" height="337"></div>
<div class="body"><div class="kind">{e(p['kind'])}</div><h3>{e(p['name'])}</h3><p>{e(p['line'])}</p><div class="tags">{''.join(f'<span>{e(v)}</span>' for _, v in p['facts'][1:2])}</div><div class="more">Case study and live demo →</div></div></a>"""
    return head(f"{NAME} · Finance, real estate, sales and AI projects", f"{NAME}: Cal Poly finance student building tools for finance, real estate, sales and AI. Five live demos.") + bar("home") + f"""
<main>
<div class="wrap">
  <section class="hero">
    <div class="eyebrow">Wealth management · enterprise sales · AI</div>
    <h1>I build the tools a team <em>wishes it had</em>.</h1>
    <p class="lede">I'm {NAME}, a finance student at Cal Poly (B.S. Business Administration, Finance concentration, Economics minor, Dean's List). I'm looking for internships in wealth management, enterprise sales, AI startups and AI security, and I'm open to other roles in finance and real estate. Instead of telling you I can analyze deals, research companies and work with AI, here are five tools I built with Claude Code that do it. Each one has a live demo you can click through in a minute.</p>
    <div class="actions"><a class="btn primary" href="compass.html">Try the COMPASS demo</a><a class="btn" href="#work">See all five projects</a><a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">Connect on LinkedIn ↗</a></div>
    <div class="proof"><div><b>5</b><span>working projects, each with a live demo</span></div><div><b>26</b><span>free public sources COMPASS researches per account</span></div><div><b>9</b><span>AI agents in Studio Crew, with 4 human approval stops</span></div><div><b>400+</b><span>automated tests across the projects</span></div></div>
  </section>
</div>
<section class="block" id="work"><div class="wrap">
  <div class="sec-h"><h2>Projects</h2><p>Click any project for the problem, what I built and a live demo.</p></div>
  <div class="grid">{card(feat, 'feature')}{''.join(card(p) for p in rest)}</div>
</div></section>
<section class="block"><div class="wrap">
  <div class="sec-h"><h2>What I bring to a team</h2></div>
  <div class="cols">
    <div class="col"><h3>Finance and real estate</h3><p>Cash flow, cap rates, sensitivity to rates, SEC filings and disclosures. Breakline and Market Lens are those skills turned into software.</p></div>
    <div class="col"><h3>Sales and research</h3><p>I know what makes an account worth a call: funding, hiring, tech stack, timing. COMPASS ranks who to call first and why.</p></div>
    <div class="col"><h3>AI that I can explain</h3><p>Agents with clear jobs, guardrails and human approval, and numbers with sources. I'd rather show my work than guess.</p></div>
  </div>
</div></section>
</main>""" + foot()


def case(i):
    p = PROJECTS[i]
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    built = "".join(f"<li><b>{e(t)}.</b> {e(d)}</li>" for t, d in p["built"])
    shows = "".join(f"<li>{e(s)}</li>" for s in p["shows"])
    facts = "".join(f"<div><b>{e(k)}</b><span>{e(v)}</span></div>" for k, v in p["facts"])
    return head(f"{p['name']} · {NAME}", p["line"], 1) + bar("work", 1) + f"""
<main><div class="wrap narrow">
  <section class="cs-hero">
    <div class="crumbs"><a href="../index.html#work">Projects</a> / {e(p['name'])}</div>
    <h1>{e(p['name'])}</h1>
    <p class="lede">{e(p['line'])}</p>
    <div class="actions"><a class="btn primary" href="{p['demo']}">Open the live demo →</a><a class="btn" href="../index.html#work">All projects</a></div>
    <div class="facts">{facts}</div>
  </section>
  <a href="{p['demo']}" class="shotbig" style="display:block"><img src="../assets/shots/{p['slug']}.jpg" alt="{e(p['name'])} demo screenshot" width="768" height="337"></a>
  <div class="prose">
    <div><h2>The problem</h2><p>{e(p['problem'])}</p></div>
    <div><h2>What I built</h2><ul>{built}</ul></div>
    <div><h2>What it shows about how I work</h2><ul>{shows}</ul></div>
    <div class="callout">{e(p['limits'])}</div>
  </div>
  <div class="next"><a href="{p['demo']}"><small>Try it</small>Open the {e(p['name'])} demo →</a><a href="{nxt['slug']}.html" style="text-align:right"><small>Next project</small>{e(nxt['name'])} →</a></div>
</div></main>""" + foot(1)


def about():
    return head(f"About · {NAME}", f"About {NAME}: what I'm looking for and how I work.") + bar("about") + f"""
<main><div class="wrap narrow">
  <section class="cs-hero">
    <div class="eyebrow">About</div>
    <h1>Hi, I'm {NAME}.</h1>
    <p class="lede">I study Business Administration with a Finance concentration and an Economics minor at Cal Poly San Luis Obispo (Orfalea College of Business, expected May 2028, Dean's List). I'm involved in the Cal Poly Real Estate Club, the Financial Management Association and the Entrepreneurship Club.</p>
  </section>
  <div class="prose">
    <div><h2>How I work</h2><ul>
      <li><b>I build to learn.</b> When I want to understand a market, I build a tool for it: prospecting (COMPASS), markets (Market Lens), real estate (Breakline).</li>
      <li><b>I show my sources.</b> Every score, claim and number in my projects says where it came from, or says it's a guess.</li>
      <li><b>I keep people in charge.</b> My AI agents draft and check; people approve, spend and send.</li>
      <li><b>I watch costs.</b> My projects run on free public data, and paid services stay off unless someone opts in.</li></ul></div>
    <div><h2>What I'm looking for</h2><p>Internships in wealth management, enterprise sales, AI startups and AI security. I'm open to other roles too, especially in finance and real estate. I've also completed CBRE's sales, facilities management and commercial real estate job simulations on Forage, and I've worked client-facing jobs in busy restaurants and a campus recreation center. I'm happy to walk you through any of these projects on a call.</p></div>
    <div class="callout">The quickest way to reach me is <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">LinkedIn</a>.</div>
  </div>
  <div class="next"><a href="index.html#work"><small>See the work</small>All five projects →</a></div>
</div></main>""" + foot()


if __name__ == "__main__":
    (ROOT / "projects").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(home(), encoding="utf-8")
    (ROOT / "about.html").write_text(about(), encoding="utf-8")
    for i, p in enumerate(PROJECTS):
        (ROOT / "projects" / f"{p['slug']}.html").write_text(case(i), encoding="utf-8")
    print("built", 2 + len(PROJECTS), "pages")


# ---------------------------------------------------------------- back-to-site button on every demo
BACK = ('<a data-site-back href="{href}" aria-label="Back to Jaiden Crow\'s website" style="position:fixed;z-index:2147483000;'
        'left:calc(14px + env(safe-area-inset-left, 0px));bottom:calc(14px + env(safe-area-inset-bottom, 0px));display:inline-flex;align-items:center;gap:6px;'
        'padding:9px 14px;border-radius:999px;background:#141416;color:#fff;font:600 13px/1 Inter,system-ui,sans-serif;text-decoration:none;'
        'box-shadow:0 8px 24px rgba(0,0,0,.35);border:1px solid rgba(255,255,255,.18)">&larr; Jaiden Crow</a>')


def add_back_buttons():
    pages = [(ROOT / "compass.html", "index.html#work"), (ROOT / "classic.html", "index.html#work")]
    pages += [(p, "../index.html#work") for p in (ROOT / "demos").glob("*.html") if p.name not in ("index.html", "hungover-guy.html")]
    for p, href in pages:
        s = p.read_text(encoding="utf-8")
        if "data-site-back" in s:
            continue
        tag = BACK.format(href=href)
        s = s.replace("</body>", tag + "\n</body>", 1) if "</body>" in s else s + "\n" + tag + "\n"
        p.write_text(s, encoding="utf-8")
        print("back button:", p.name)


if __name__ == "__main__":
    add_back_buttons()
