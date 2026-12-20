"""Regenerate the static portfolio with Python 3. No dependencies required."""

from html import escape
from pathlib import Path

from engineering_tools import TOOLS
from projects import (
    BCI_RESULTS, CONSTRUCTION_RESULTS, FIRE_RESULTS, FOOD_PAPER, PROJECTS,
    URBAN_RESULTS, WAREHOUSE_RESULTS,
)

ROOT = Path(__file__).resolve().parents[1]
NAME = "Dmitrii Okoneshnikov"
EMAIL = "mailto:d.okoneshnikov@proton.me"
CONTACT = (
    ("GitHub", "https://github.com/MagicWinnie"),
    ("LinkedIn", "https://www.linkedin.com/in/dmitrii-okoneshnikov/"),
    ("Email", EMAIL),
)
NAV = (
    ("Projects", "projects/"), ("Experience", "experience.html"),
    ("Awards", "awards.html"), ("Research", "research.html"),
    ("Engineering tools", "tools.html"),
)


def links(items, *, arrow=False):
    indicator = ' <span aria-hidden="true">↗</span>' if arrow else ""
    return "".join(f'<li><a href="{escape(url)}">{escape(label)}{indicator}</a></li>' for label, url in items)


def technology_list(items):
    return '<ul class="technology-list">' + "".join(f"<li>{escape(item)}</li>" for item in items) + "</ul>"


def write_page(path, title, description, body, active="", root=""):
    current = ' aria-current="location"' if path.count("/") > 1 else ' aria-current="page"'
    nav = "".join(
        f'<a href="{root}{url}"{current if active == label else ""}>{label}</a>'
        for label, url in NAV
    )
    page_title = f"{title} · {NAME}" if title else f"{NAME} · Backend & Distributed Systems"
    canonical = "https://magicwinnie.github.io/" + path.removesuffix("index.html")
    markup = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#1d1b18">
  <meta name="robots" content="noindex">
  <link rel="canonical" href="{canonical}">
  <link rel="stylesheet" href="{root}index.css">
  <title>{escape(page_title)}</title>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="rail-inner">
      <a class="brand" href="{root or "./"}"{' aria-current="page"' if not title else ''}>{NAME}</a>
      <nav class="site-nav" aria-label="Main navigation">
        {nav}
      </nav>
      <nav class="contact-nav" aria-label="Contact"><ul class="link-list">{links(CONTACT)}</ul></nav>
    </div>
  </header>
  <main id="main" class="page" tabindex="-1">{body}
  </main>
</body>
</html>
"""
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(markup, encoding="utf-8", newline="\n")


def intro(title, summary):
    return f"""
    <header class="page-intro">
      <h1>{escape(title)}</h1>
      <p class="lede">{escape(summary)}</p>
    </header>"""


def project_row(project, base):
    slug = project["slug"]
    return f"""
    <li class="project-row">
      <a href="{base}{slug}/" aria-labelledby="{slug}-title">
        <div class="project-meta"><span>{project['year']}</span><span>{escape(project['category'])}</span></div>
        <div class="project-text">
          <h3 id="{slug}-title">{escape(project['title'])}</h3>
          <p>{escape(project['summary'])}</p>
        </div>
        <span class="project-arrow" aria-hidden="true">→</span>
      </a>
    </li>"""


def project_index(projects, base):
    return '<ul class="project-index" role="list">' + "".join(project_row(p, base) for p in projects) + "</ul>"


def build_home():
    body = f"""
    <header class="home-intro">
      <p class="role">Software engineer</p>
      <h1>Dmitrii <span>Okoneshnikov</span></h1>
      <div class="intro-details">
        <p class="intro-copy">I develop distributed payment services using Java, Spring Boot, and Apache Kafka, with previous experience building Python backend systems. My projects span autonomous robotics, compiler engineering, digital twins, and applied AI.</p>
        <div class="intro-note">
          <p>Novosibirsk, Russia<br>Open to international relocation</p>
        </div>
      </div>
    </header>
    <section aria-labelledby="selected">
      <div class="section-head">
        <h2 id="selected">Selected projects</h2>
        <a href="projects/">All projects <span aria-hidden="true">→</span></a>
      </div>
      {project_index(PROJECTS[:4], "projects/")}
    </section>"""
    write_page("index.html", "", "Dmitrii Okoneshnikov, software engineer working on backend services and distributed systems. Selected work in robotics, applied AI, and systems engineering.", body)


def build_projects():
    description = "Case studies on anomaly analysis, autonomous flight, compiler construction, and digital twins."
    index = intro("Projects", description) + f"""
    <section aria-labelledby="case-studies">
      <h2 id="case-studies" class="visually-hidden">Case studies</h2>
      {project_index(PROJECTS, "")}
    </section>"""
    write_page("projects/index.html", "Projects", description, index, "Projects", "../")

    for project in PROJECTS:
        title, summary = project["title"], project["summary"]
        figures = "".join(
            f"""
            <figure>
              <img src="{escape(src)}" width="{width}" height="{height}" alt="{escape(alt)}" loading="lazy">
              <figcaption>{escape(caption)}</figcaption>
            </figure>"""
            for src, width, height, alt, caption in project.get("images", [])
        )
        details = f"""
    <article class="case-study">
      <header class="page-intro">
        <a class="back-link" href="../">← All projects</a>
        <p class="eyebrow">{escape(project['category'])} <span aria-hidden="true">·</span> {project['year']}</p>
        <h1>{escape(title)}</h1>
        <p class="lede">{escape(summary)}</p>
        <p class="context">{escape(project['context'])}</p>
      </header>
      <div class="case-layout">
        <div class="reading">
          <section><h2>Problem</h2><p>{escape(project['problem'])}</p></section>
          <section><h2>Architecture</h2><p>{escape(project['architecture'])}</p>
            <figure class="flow">
              <figcaption>System overview</figcaption>
              <ol>{''.join(f'<li>{escape(step)}</li>' for step in project['flow'])}</ol>
            </figure>
          </section>
          <section><h2>My contributions</h2>
            <ul>{''.join(f'<li>{escape(item)}</li>' for item in project['contributions'])}</ul>
          </section>
          <section><h2>Results and scope</h2><p>{escape(project['result'])}</p></section>
          {f'<section><h2>Example predictions</h2><div class="project-images">{figures}</div></section>' if figures else ''}
        </div>
        <aside class="case-aside">
          <div class="panel"><h2>Technology stack</h2>{technology_list(project['stack'])}</div>
          {'<div class="panel"><h2>Related links</h2><ul class="related">' + links(project['links']) + '</ul></div>' if project['links'] else ''}
        </aside>
      </div>
    </article>"""
        write_page(f"projects/{project['slug']}/index.html", title, summary, details, "Projects", "../../")


def build_experience():
    description = "Software engineering experience in banking payments, commercial Python services, and campus facilities software."
    body = intro("Experience", description) + """
    <div class="case-layout">
      <section class="timeline" aria-labelledby="employment">
        <h2 id="employment" class="visually-hidden">Employment</h2>
        <article class="entry">
          <p class="eyebrow">Jan 2026–present · Novosibirsk</p>
          <h3>Java Software Engineer</h3><p class="context">Digital banking</p>
          <p>I develop distributed services that process a high volume of payments. I joined in January and was promoted from intern to software engineer in April 2026.</p>
          <ul>
            <li>Helped migrate payment services by testing backward compatibility and rolling out changes in stages.</li>
            <li>Built a configurable HTTP integration module to simplify adding payment providers and reduce repeated setup code across services.</li>
            <li>Extended Kafka test tooling, optimized database queries, and automated database alert migration.</li>
            <li>Participate in production releases, share on call duties, and investigate incidents.</li>
          </ul>
        </article>
        <article class="entry">
          <p class="eyebrow">Dec 2023–Dec 2025 · Remote</p>
          <h3>Python Backend Developer</h3><p class="context">MIDA PLUS</p>
          <ul>
            <li>Built six FastAPI microservices for customer management, access control, and lead processing.</li>
            <li>Reduced bulk data retrieval time by 48% in a performance benchmark by batching MongoDB queries.</li>
            <li>Implemented subscription services, integrations with payment providers, and transaction retries.</li>
            <li>Automated service scaffolding, testing, and deployment, and set up health checks, monitoring, and alerts.</li>
          </ul>
        </article>
        <article class="entry">
          <p class="eyebrow">Aug–Nov 2023 · Contract</p>
          <h3>Python Backend Developer</h3><p class="context">Peter the Great St. Petersburg Polytechnic University</p>
          <p>Developed the backend for MetaCampus Polytech, including facilities and inventory APIs, PostgreSQL migrations, Keycloak access controls, and IFC and spreadsheet imports.</p>
          <a href="projects/metacampus-polytech/">MetaCampus case study ↗</a>
        </article>
        <article class="entry">
          <p class="eyebrow">Jul 2022–Dec 2023</p>
          <h3>Freelance Backend Developer</h3>
          <p>Built services for customer support and administration with persistent user profiles, conversation flows, message scheduling, and usage statistics. Designed REST APIs, data models, and containerized deployments.</p>
        </article>
      </section>
      <aside class="case-aside">
        <section class="panel">
          <h2>Education</h2>
          <h3>Novosibirsk State University</h3>
          <p>MSc, Computer Science and Engineering<br>2026–2028 (expected)</p>
          <h3>Innopolis University</h3>
          <p>BSc, Computer Science<br>2022–2026 · GPA 4.80/5.00</p>
        </section>
        <section class="panel">
          <h2>Technical skills</h2>
          <h3>Backend</h3><p>Java, Python, SQL, C++, Spring Boot, Spring WebFlux, FastAPI, REST APIs</p>
          <h3>Data and infrastructure</h3><p>PostgreSQL, MongoDB, Kafka, Redis, RabbitMQ, Docker, Kubernetes, CI/CD</p>
          <h3>Testing and observability</h3><p>Unit and integration testing, pytest, Prometheus, Grafana</p>
        </section>
        <section class="panel">
          <h2>Certifications</h2>
          <p>Cambridge C1 Advanced, Grade A. Score 206/210, equivalent to CEFR C2.</p>
          <p>Professional Retraining Diploma in Mobile Application Development, Novosibirsk State University, 2026.</p>
        </section>
      </aside>
    </div>"""
    write_page("experience.html", "Experience", description, body, "Experience")


def build_awards():
    suai = "Saint Petersburg State University of Aerospace Instrumentation"
    records = [
        ("fire", "2025", "NTO · Flying Robotics", "Fire detection and mapping with two UAVs", "1st place",
         suai, "Led a team of three building a system to detect and map simulated fires. "
         "Wrote autonomous flight routines for two UAVs, integrated their telemetry, and helped build the web ground station and fire detection pipeline.",
         "multi-uav-fire-detection", [("Official results and event coverage", FIRE_RESULTS), ("Host university article", "https://new.guap.ru/pubs/24529")]),
        ("urban", "2024", "NTO · Flying Robotics", "Autonomous UAV navigation and urban transportation", "1st place",
         suai, "Led software development for a team of four building a UAV for urban transportation and parking inspection. "
         "Developed the autonomous flight routines and license plate recognition pipeline. Integrated the UAV with the competition server.",
         "autonomous-uav-navigation", [("Official results", URBAN_RESULTS), ("Host university article", "https://new.guap.ru/pubs/20448")]),
        ("construction", "2023", "NTO · IT in Construction", "Construction digital twin and BIM automation", "1st place",
         "Peter the Great St. Petersburg Polytechnic University",
         "Developed computer vision and geometry reconstruction tools and integrated them with the Raspberry team’s BIM and CAD workflow.",
         "construction-digital-twin", [("Host university article", CONSTRUCTION_RESULTS)]),
        ("warehouse", "2023", "NTO · Flying Robotics", "Warehouse inventory management", "1st place",
         suai, "Led a team of four building a drone for warehouse inventory. "
         "Developed corridor mapping, QR code recognition, and navigation using rangefinders. Helped plan routes and built tools to generate warehouse layouts for simulation.",
         "warehouse-inventory-uav", [("Official results", WAREHOUSE_RESULTS), ("Host university article", "https://new.guap.ru/pubs/11583")]),
        ("neuro", "2020", "NTI · Neurotechnology and Cognitive Sciences", "P300 brain–computer interface", "Individual and team winner",
         "Moscow State University of Psychology and Education",
         "Contributed embedded software, EEG processing, and stimulus synchronization to a prototype for assistive text entry.",
         "p300-brain-computer-interface", [("Official results", BCI_RESULTS)]),
    ]
    cards = []
    for key, year, title, project, award, host, role, slug, sources in records:
        cards.append(f"""
      <article class="award" id="{key}">
        <p class="eyebrow">{year}</p>
        <div class="award-main"><h3>{escape(title)}</h3><p>{escape(project)}</p></div>
        <span class="award-place">{escape(award)}</span>
        <div class="award-details">
          <p class="context">{escape(host)}</p><p>{escape(role)}</p>
          <ul class="link-list">{links([("Project case study", f"projects/{slug}/"), *sources])}</ul>
        </div>
      </article>""")
    description = "Four wins in the university track of the National Technology Olympiad, plus earlier school and robotics competitions."
    body = intro("Awards", description) + f"""
    <section aria-labelledby="nto-wins">
      <h2 id="nto-wins">National competition wins</h2>
      {''.join(cards)}
    </section>
    <section class="earlier reading">
      <h2>Earlier results</h2>
      <ul>
        <li>2022 · NTO prizewinner in the school track in both Advanced Manufacturing Technology and Neurotechnology and Cognitive Sciences.</li>
        <li>2021 · Second prize in the ISSC school section for <a href="projects/food-recognition/">automatic food recognition</a>, and second place in Innopolis Open Robotics (Intelligent UAVs).</li>
        <li>2020 and 2019 · Innopolis Open Robotics winner, Intelligent UAVs.</li>
        <li>2019 · Russian Open Self-Driving Cup winner.</li>
        <li>2018 · First place in the individual Dobot Smarter Manufacturing Challenge event and a silver medal at RoboCom International.</li>
      </ul>
    </section>"""
    write_page("awards.html", "Awards", description, body, "Awards")


def build_research():
    description = "Publications and academic work on code comprehension, anomaly explanation, and computer vision."
    body = intro("Research", description) + f"""
    <div class="reading">
      <article class="entry">
        <p class="eyebrow">CSAI 2025 · ACM proceedings · Published March 2026</p>
        <h2>Estimating Code Comprehension Time Using Large Language Models: A Time Based Evaluation of Java Code Understanding</h2>
        <p>We compared predictions from five language models with human comprehension times for 371 Java files from Apache Hive. Gemini 2.0 Flash showed the closest alignment with human measurements. Other models showed systematic biases or inconsistent predictions.</p>
        <ul class="link-list research-links">{links([("Read the ACM paper", "https://doi.org/10.1145/3788149.3788237")], arrow=True)}</ul>
      </article>
      <article class="entry" id="thesis">
        <p class="eyebrow">Bachelor’s thesis · Innopolis University · 2026</p>
        <h2>Automated Anomaly Explanation in Business Intelligence Dashboards Using Self-Hosted Large Language Models</h2>
        <p>I designed the dashboard architecture and built the Python pipeline for detecting anomalies in time series, ranking contributing segments, and generating explanations with locally hosted language models. We evaluated 15 cases using real and synthetic data.</p>
        <ul class="link-list research-links">{links([("Read the case study", "projects/anomaly-explanation/")], arrow=True)}</ul>
      </article>
      <article class="entry" id="food-recognition">
        <p class="eyebrow">ISSC 2021 · Novosibirsk State University</p>
        <h2>Automatic Food Recognition in Images</h2>
        <p>We built a prototype that used Mask R-CNN instance segmentation to identify foods in a photo and estimate their calorie content. The research abstract appears on page 231 of the proceedings, which are in Russian.</p>
        <ul class="link-list research-links">{links([("Conference proceedings (PDF)", FOOD_PAPER), ("Food Recognition case study", "projects/food-recognition/")], arrow=True)}</ul>
      </article>
    </div>"""
    write_page("research.html", "Research", description, body, "Research")


def build_tools():
    description = "Browser utilities for computer vision."
    body = intro("Engineering tools", description) + '<div class="reading">'
    for title, summary, path, workspace in TOOLS:
        body += f'<article class="entry"><h2><a href="{path}">{title}</a></h2><p>{summary}</p></article>'
        page = '<a class="back-link" href="../../tools.html">← Engineering tools</a>' + intro(title, summary)
        write_page(path, title, summary, page + workspace, "Engineering tools", "../../")
    write_page("tools.html", "Engineering tools", description, body + "</div>", "Engineering tools")


def build_not_found():
    body = """
    <header class="page-intro">
      <p class="eyebrow">404</p>
      <h1>Page not found</h1>
      <p class="lede">The link may be out of date, or the address may contain a typo.</p>
    </header>
    <a href="/">Back to the homepage <span aria-hidden="true">→</span></a>"""
    write_page("404.html", "Page not found", "The requested page could not be found.", body, root="/")


if __name__ == "__main__":
    build_home()
    build_projects()
    build_experience()
    build_awards()
    build_research()
    build_tools()
    build_not_found()
