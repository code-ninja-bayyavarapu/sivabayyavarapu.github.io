#!/usr/bin/env python3
"""Generate multi-page portfolio HTML from data/*.json. Research pages stay separate."""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ASSET_V = "redesign1"


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def esc(s: str | None) -> str:
    return html.escape(s or "", quote=True)


def link_or_text(label: str, href: str | None) -> str:
    if href:
        return f'<a href="{esc(href)}" target="_blank" rel="noopener noreferrer">{esc(label)}</a>'
    return esc(label)


def nav(active: str, depth: int = 0) -> str:
    prefix = "../" * depth if depth else "/"
    # Use absolute paths for clarity on GitHub Pages custom domain
    items = [
        ("/", "Home", "home"),
        ("/research/", "Research", "research"),
        ("/experience/", "Experience", "experience"),
        ("/service/", "Service", "service"),
        ("/speaking/", "Speaking", "speaking"),
        ("/recognition/", "Recognition", "recognition"),
        ("/articles/", "Articles", "articles"),
    ]
    more = [
        ("/mentorship/", "Mentorship", "mentorship"),
        ("/contact/", "Contact", "contact"),
    ]
    primary = []
    for href, label, key in items:
        cls = ' class="is-active"' if key == active else ""
        aria = ' aria-current="page"' if key == active else ""
        primary.append(f'<a href="{href}"{cls}{aria}>{label}</a>')
    more_html = []
    for href, label, key in more:
        cls = ' class="is-active"' if key == active else ""
        aria = ' aria-current="page"' if key == active else ""
        more_html.append(f'<a href="{href}"{cls}{aria}>{label}</a>')
    return f"""
  <div class="wrap topbar-inner">
    <a class="brand brand-mark" href="/">Siva Bayyavarapu</a>
    <nav class="main-nav" aria-label="Primary navigation">
      {''.join(primary)}
      <details class="nav-more">
        <summary>More</summary>
        <div class="nav-more-panel">{''.join(more_html)}</div>
      </details>
    </nav>
    <button class="theme-toggle" type="button" aria-label="Toggle color theme" title="Toggle color theme"></button>
    <button class="nav-toggle" type="button" aria-label="Open menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>"""


def sidebar(profile: dict) -> str:
    creds = " · ".join(
        f'<a href="{esc(c["href"])}" target="_blank" rel="noopener noreferrer">{esc(c["label"])}</a>'
        for c in profile["credentials"]
    )
    profiles = "".join(
        f'<li><a href="{esc(p["href"])}" target="_blank" rel="me noopener noreferrer">{esc(p["label"])}</a></li>'
        for p in profile["profiles"]
    )
    m = profile["mentorship"]
    return f"""
    <aside class="profile-sidebar" aria-label="Professional profile">
      <img class="sidebar-photo" src="{esc(profile["photo"])}" alt="Portrait of {esc(profile["short_name"])}" width="180" height="180" />
      <p class="sidebar-name">{esc(profile["full_name"])}</p>
      <p class="sidebar-role">{esc(profile["role"])}</p>
      <p class="sidebar-creds">{creds}</p>
      <p class="sidebar-affiliation"><a href="{esc(profile["affiliation"]["href"])}" target="_blank" rel="noopener noreferrer">{esc(profile["affiliation"]["label"])}</a></p>
      <p class="sidebar-location">{esc(profile["location"])}</p>
      <ul class="sidebar-profiles">{profiles}</ul>
      <div class="sidebar-mentor">
        <a class="sidebar-mentor-title" href="{esc(m["cert_href"])}" target="_blank" rel="noopener noreferrer">{esc(m["title"])}<span>{esc(m["subtitle"])}</span></a>
        <a class="sidebar-book" href="{esc(m["book_href"])}" target="_blank" rel="noopener noreferrer">{esc(m["book_label"])}</a>
      </div>
    </aside>"""


def page_shell(
    *,
    title: str,
    description: str,
    canonical: str,
    active: str,
    content: str,
    profile: dict,
    depth: int = 0,
    extra_head: str = "",
    show_sidebar: bool = True,
) -> str:
    css_href = "/assets/styles.css?v=" + ASSET_V
    js_href = "/assets/site.js?v=" + ASSET_V
    side = sidebar(profile) if show_sidebar else ""
    frame_class = "page-frame has-sidebar" if show_sidebar else "page-frame"
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <script>
      (function () {{
        var path = location.pathname || "";
        if (/\\/index\\.html$/i.test(path)) {{
          location.replace(path.replace(/index\\.html$/i, "") + location.search + location.hash);
        }}
      }})();
    </script>
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}" />
    <meta name="robots" content="index,follow" />
    <link rel="canonical" href="{esc(canonical)}" />
    <link rel="icon" href="/assets/profile-photo.jpg" type="image/jpeg" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="{esc(canonical)}" />
    <meta property="og:title" content="{esc(title)}" />
    <meta property="og:description" content="{esc(description)}" />
    <meta property="og:image" content="https://sivabayyavarapu.com/assets/social-card.png" />
    <link rel="stylesheet" href="{css_href}" />
    {extra_head}
  </head>
  <body class="site-shell">
    <a class="skip-link" href="#main-content">Skip to content</a>
    <header class="topbar" id="site-header">{nav(active, depth)}</header>
    <div class="wrap {frame_class}">
      {side}
      <main class="page-main" id="main-content">
        {content}
      </main>
    </div>
    <footer class="site-footer">
      <div class="wrap footer-inner">
        <p>© 2026 Siva Bayyavarapu</p>
        <p><a href="/research/">Research</a> · <a href="/service/">Service</a> · <a href="/contact/">Contact</a></p>
      </div>
    </footer>
    <script src="{js_href}"></script>
  </body>
</html>
"""


def table(headers: list[str], rows: list[list[str]]) -> str:
    th = "".join(f"<th>{h}</th>" for h in headers)
    body = []
    for row in rows:
        body.append("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>")
    return f'<div class="table-scroll"><table class="data-table"><thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'


def build_home(profile, home, articles) -> str:
    pubs = "".join(
        f"""<article class="list-card">
          <h3><a href="{esc(p["href"])}">{esc(p["title"])}</a></h3>
          <p class="meta">{esc(p["authors"])}</p>
          <p class="meta">{esc(p["venue"])}</p>
          <p class="actions"><a href="{esc(p["href"])}">Details</a> · <a href="{esc(p["doi"])}" target="_blank" rel="noopener noreferrer">DOI</a></p>
        </article>"""
        for p in home["selected_publications"]
    )
    leads = "".join(
        f'<li><a href="{esc(i["href"])}" target="_blank" rel="noopener noreferrer">{esc(i["label"])}</a></li>'
        for i in home["leadership_highlights"]
    )
    honors = "".join(
        f'<li><a href="{esc(i["href"])}" target="_blank" rel="noopener noreferrer">{esc(i["label"])}</a></li>'
        for i in home["selected_honors"]
    )
    arts = "".join(
        f"""<article class="list-card">
          <h3><a href="{esc(a["href"])}" target="_blank" rel="noopener noreferrer">{esc(a["title"])}</a></h3>
          <p class="meta">{esc(a["source"])} · {esc(a["detail"])}</p>
          <p>{esc(a["summary"])}</p>
        </article>"""
        for a in articles[:2]
    )
    content = f"""
        <header class="page-intro">
          <p class="eyebrow">Professional overview</p>
          <h1>{esc(profile["full_name"])}</h1>
          <p class="lede">{esc(profile["role"])}</p>
          <p class="intro-text">{esc(profile["about"])}</p>
        </header>
        <section class="content-section">
          <div class="section-head">
            <h2>Selected publications</h2>
            <a class="section-link" href="/research/">View all publications</a>
          </div>
          <div class="stack-list">{pubs}</div>
        </section>
        <section class="content-section">
          <div class="section-head">
            <h2>Professional leadership</h2>
            <a class="section-link" href="/service/">View professional service</a>
          </div>
          <ul class="plain-list">{leads}</ul>
        </section>
        <section class="content-section">
          <div class="section-head">
            <h2>Selected honors</h2>
            <a class="section-link" href="/recognition/">View recognition</a>
          </div>
          <ul class="plain-list">{honors}</ul>
        </section>
        <section class="content-section">
          <div class="section-head">
            <h2>Recent technical articles</h2>
            <a class="section-link" href="/articles/">View articles</a>
          </div>
          <div class="stack-list">{arts}</div>
        </section>
"""
    person_ld = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": profile["full_name"],
        "alternateName": profile["short_name"],
        "jobTitle": "Lead Software Engineer",
        "worksFor": {"@type": "Organization", "name": profile["employer"]},
        "url": "https://sivabayyavarapu.com/",
        "image": "https://sivabayyavarapu.com/assets/profile-photo.jpg",
        "email": profile["email"],
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Indianapolis",
            "addressRegion": "IN",
            "addressCountry": "US",
        },
        "sameAs": [p["href"] for p in profile["profiles"]]
        + [c["href"] for c in profile["credentials"]]
        + [profile["affiliation"]["href"]],
    }
    extra = f'<script type="application/ld+json">{json.dumps(person_ld, indent=2)}</script>'
    return page_shell(
        title="Siva Bayyavarapu | Enterprise Integration & Cloud Systems",
        description="Lead Software Engineer and researcher working on enterprise integration, cloud systems, distributed platforms, and trustworthy AI.",
        canonical="https://sivabayyavarapu.com/",
        active="home",
        content=content,
        profile=profile,
        extra_head=extra,
    )


def build_experience(profile, experience) -> str:
    blocks = []
    for job in experience:
        highlights = ""
        if job.get("highlights"):
            highlights = "<ul>" + "".join(f"<li>{esc(h)}</li>" for h in job["highlights"]) + "</ul>"
        blocks.append(
            f"""<article class="experience-item">
            <div class="experience-head"><h2>{esc(job["org"])}</h2><time>{esc(job["period"])}</time></div>
            <p class="meta">{esc(job["title"])}</p>
            <p>{esc(job["summary"])}</p>
            {highlights}
          </article>"""
        )
    content = f"""
        <header class="page-intro"><h1>Professional experience</h1>
        <p class="intro-text">Employment history in reverse chronological order, focused on enterprise platforms, integration, and distributed systems.</p></header>
        <div class="stack-list">{''.join(blocks)}</div>
"""
    return page_shell(
        title="Professional Experience | Siva Bayyavarapu",
        description="Professional experience of Siva Bayyavarapu across Docusign, Salesforce, and prior engineering roles.",
        canonical="https://sivabayyavarapu.com/experience/",
        active="experience",
        content=content,
        profile=profile,
        depth=1,
    )


def build_service(profile, service) -> str:
    standards = "".join(
        f"""<article class="list-card">
          <h3>{link_or_text(s["role"] + ", " + s["body"], s.get("href"))}</h3>
          <p class="meta">{esc(s["organization"])} · {esc(s["period"])} · {esc(s["status"])}</p>
          <p>{esc(s["description"])}</p>
        </article>"""
        for s in service["standards"]
    )
    society = "".join(
        f"<li><strong>{esc(s['role'])}</strong> — {link_or_text(s['organization'], s.get('href'))} <span class=\"meta\">({esc(s['period'])} · {esc(s.get('status', 'verified'))})</span></li>"
        for s in service["society_leadership"]
    )
    chair_rows = [
        [
            esc(r["conference"]),
            esc(r["year"]),
            esc(r["role"]),
            link_or_text("Reference", r["href"]) if r.get("href") else "—",
        ]
        for r in service["chair_appointments"]
    ]
    tpc_rows = [
        [
            esc(r["name"]),
            esc(r["acronym"]),
            esc(r["year"]),
            esc(r["role"]),
            link_or_text("Reference", r["href"]) if r.get("href") else "—",
        ]
        for r in service["tpc"]
    ]
    journal_rows = [
        [esc(r["journal"]), esc(r["publisher"]), esc(r["role"]), esc(r["period"])]
        for r in service["journal_review"]
    ]
    conf_rev = "".join(f"<li>{esc(r['venue'])} ({esc(r['year'])})</li>" for r in service["conference_review"] if "CONFIRM" not in (r.get("notes") or ""))
    judging = "".join(
        f"<li><strong>{esc(j['role'])}</strong> — {link_or_text(j['activity'], j.get('href'))} <span class=\"meta\">({esc(j['period'])})</span></li>"
        for j in service["judging"]
    )
    m = service["summary_metrics"]
    content = f"""
        <header class="page-intro"><h1>Professional service</h1>
        <p class="intro-text">Standards development, society leadership, conference appointments, peer review, and independent evaluation. Public references are linked where available.</p></header>
        <section class="content-section"><h2>Standards development</h2><div class="stack-list">{standards}</div></section>
        <section class="content-section"><h2>Professional society leadership</h2><ul class="plain-list">{society}</ul></section>
        <section class="content-section"><h2>Conference leadership and chair appointments</h2>
        {table(["Conference", "Year", "Role", "Official reference"], chair_rows)}</section>
        <section class="content-section"><h2>Technical program committees</h2>
        {table(["Conference", "Acronym", "Year", "Role", "Official reference"], tpc_rows)}</section>
        <section class="content-section"><h2>Journal peer review</h2>
        {table(["Journal", "Publisher", "Role", "Period"], journal_rows)}
        <p class="note">Review counts are held privately to preserve reviewer confidentiality. Web of Science records a substantial verified reviewing profile.</p></section>
        <section class="content-section"><h2>Conference peer review</h2><ul class="compact-columns">{conf_rev}</ul></section>
        <section class="content-section"><h2>Independent judging and evaluation</h2><ul class="plain-list">{judging}</ul></section>
        <section class="content-section"><h2>Service summary</h2>
        <ul class="plain-list">
          <li>Conference chair appointments listed: {m["chair_appointments"]}</li>
          <li>TPC appointments listed: {m["tpc_appointments"]}</li>
          <li>Conference reviewing venues listed: {m["conference_review_venues"]}</li>
          <li>Journal reviewing venues listed: {m["journal_review_venues"]}</li>
          <li>Independent judging activities listed: {m["judging_activities"]}</li>
        </ul>
        <p class="note">{esc(m["notes"])}</p></section>
"""
    return page_shell(
        title="Professional Service | Siva Bayyavarapu",
        description="IEEE standards leadership, society roles, conference chairs, TPC service, peer review, and judging.",
        canonical="https://sivabayyavarapu.com/service/",
        active="service",
        content=content,
        profile=profile,
        depth=1,
    )


def build_speaking(profile, speaking) -> str:
    def items(rows):
        return "".join(
            f"""<article class="list-card">
              <h3>{esc(r["title"])}</h3>
              <p class="meta">{esc(r["type"])} · {esc(r["event"])} · {esc(r["year"])}</p>
              <p class="actions">{link_or_text("Event page", r.get("href")) if r.get("href") else "—"}</p>
            </article>"""
            for r in rows
        )

    content = f"""
        <header class="page-intro"><h1>Speaking and presentations</h1>
        <p class="intro-text">Keynotes, invited talks, and community technical presentations. Talk types follow the verified program role.</p></header>
        <section class="content-section"><h2>Keynotes</h2><div class="stack-list">{items(speaking["keynotes"])}</div></section>
        <section class="content-section"><h2>Invited and industry talks</h2><div class="stack-list">{items(speaking["invited_talks"])}</div></section>
        <section class="content-section"><h2>Community technical talks</h2><div class="stack-list">{items(speaking["community_talks"])}</div></section>
"""
    return page_shell(
        title="Speaking | Siva Bayyavarapu",
        description="Keynotes, invited talks, and technical presentations by Siva Bayyavarapu.",
        canonical="https://sivabayyavarapu.com/speaking/",
        active="speaking",
        content=content,
        profile=profile,
        depth=1,
    )


def build_recognition(profile, recognition) -> str:
    def bullets(rows, title_key="title"):
        out = []
        for r in rows:
            label = r[title_key]
            org = r.get("organization", "")
            detail = r.get("detail") or r.get("year") or ""
            text = f"{label} — {org}"
            if detail:
                text += f" ({detail})"
            out.append(f"<li>{link_or_text(text, r.get('href'))}</li>")
        return "".join(out)

    content = f"""
        <header class="page-intro"><h1>Honors and recognition</h1>
        <p class="intro-text">Fellowships, professional grades, research awards, mentorship recognition, and selected external profiles.</p></header>
        <section class="content-section"><h2>Fellowships</h2><ul class="plain-list">{bullets(recognition["fellowships"])}</ul></section>
        <section class="content-section"><h2>Professional grades</h2><ul class="plain-list">{bullets(recognition["professional_grades"])}</ul></section>
        <section class="content-section"><h2>Research awards</h2><ul class="plain-list">{bullets(recognition["research_awards"])}</ul></section>
        <section class="content-section"><h2>Mentorship recognition</h2><ul class="plain-list">{bullets(recognition["mentorship_recognition"])}</ul></section>
        <section class="content-section"><h2>External profiles and media</h2><ul class="plain-list">{bullets(recognition["media"])}</ul></section>
"""
    return page_shell(
        title="Honors and Recognition | Siva Bayyavarapu",
        description="Fellowships, awards, and professional recognition for Siva Bayyavarapu.",
        canonical="https://sivabayyavarapu.com/recognition/",
        active="recognition",
        content=content,
        profile=profile,
        depth=1,
    )


def build_articles(profile, articles) -> str:
    cards = "".join(
        f"""<article class="list-card">
          <h2><a href="{esc(a["href"])}" target="_blank" rel="noopener noreferrer">{esc(a["title"])}</a></h2>
          <p class="meta">{esc(a["source"])} · {esc(a["detail"])}</p>
          <p>{esc(a["summary"])}</p>
          <p class="actions"><a href="{esc(a["href"])}" target="_blank" rel="noopener noreferrer">Read article</a>
          {f' · <a href="{esc(a["details_href"])}">Details</a>' if a.get("details_href") else ""}</p>
        </article>"""
        for a in articles
    )
    content = f"""
        <header class="page-intro"><h1>Technical articles</h1>
        <p class="intro-text">Independently published professional articles. Magazine pieces are listed separately from peer-reviewed research papers.</p></header>
        <div class="stack-list">{cards}</div>
"""
    return page_shell(
        title="Technical Articles | Siva Bayyavarapu",
        description="BCS ITNOW and IEEE Computer Society technical articles by Siva Bayyavarapu.",
        canonical="https://sivabayyavarapu.com/articles/",
        active="articles",
        content=content,
        profile=profile,
        depth=1,
    )


def build_mentorship(profile) -> str:
    m = profile["mentorship"]
    content = f"""
        <header class="page-intro"><h1>Mentorship and community outreach</h1>
        <p class="intro-text">Mentoring, student engagement, and community technical outreach. This page is not a commercial coaching service.</p></header>
        <section class="content-section"><h2>ADPList mentoring</h2>
          <p><a href="{esc(m["cert_href"])}" target="_blank" rel="noopener noreferrer">{esc(m["title"])} — {esc(m["subtitle"])}</a></p>
          <p><a href="{esc(m["book_href"])}" target="_blank" rel="noopener noreferrer">{esc(m["book_label"])}</a></p>
        </section>
        <section class="content-section"><h2>SCORE mentoring</h2>
          <p><a href="https://www.score.org/in/indianapolis/mentors/siva-rama-krishna-varma-bayyavarapu/" target="_blank" rel="noopener noreferrer">SCORE Indianapolis mentor</a></p>
        </section>
        <section class="content-section"><h2>IEEE student and STEM outreach</h2>
          <ul class="plain-list">
            <li>IEEE Central Indiana Section Student Activities Committee leadership and annual student branch engagement</li>
            <li>STEM Exploration Day outreach with IEEE Central Indiana Section</li>
            <li>IEEE Central Indiana Tech Talk Series presentations on governed agentic systems</li>
          </ul>
        </section>
"""
    return page_shell(
        title="Mentorship | Siva Bayyavarapu",
        description="ADPList and SCORE mentoring plus IEEE student and STEM outreach.",
        canonical="https://sivabayyavarapu.com/mentorship/",
        active="mentorship",
        content=content,
        profile=profile,
        depth=1,
    )


def build_contact(profile) -> str:
    content = f"""
        <header class="page-intro"><h1>Contact</h1>
        <p class="intro-text">Research collaboration, speaking, reviewing, and technical discussion.</p></header>
        <section class="content-section">
          <p><a class="btn btn-primary" href="mailto:{esc(profile["email"])}">{esc(profile["email"])}</a></p>
          <p class="meta">Prefer email for professional and research correspondence.</p>
        </section>
"""
    return page_shell(
        title="Contact | Siva Bayyavarapu",
        description="Contact Siva Bayyavarapu for research collaboration, speaking, and technical discussion.",
        canonical="https://sivabayyavarapu.com/contact/",
        active="contact",
        content=content,
        profile=profile,
        depth=1,
    )


def main() -> None:
    profile = load("profile.json")
    home = load("home.json")
    experience = load("experience.json")
    service = load("service.json")
    speaking = load("speaking.json")
    recognition = load("recognition.json")
    articles = load("articles.json")

    (ROOT / "index.html").write_text(build_home(profile, home, articles), encoding="utf-8")
    (ROOT / "experience" / "index.html").write_text(build_experience(profile, experience), encoding="utf-8")
    (ROOT / "service" / "index.html").write_text(build_service(profile, service), encoding="utf-8")
    (ROOT / "speaking" / "index.html").write_text(build_speaking(profile, speaking), encoding="utf-8")
    (ROOT / "recognition" / "index.html").write_text(build_recognition(profile, recognition), encoding="utf-8")
    (ROOT / "articles" / "index.html").write_text(build_articles(profile, articles), encoding="utf-8")
    (ROOT / "mentorship" / "index.html").write_text(build_mentorship(profile), encoding="utf-8")
    (ROOT / "contact" / "index.html").write_text(build_contact(profile), encoding="utf-8")

    # Shared header for research pages that inject navigation via JS (no active state).
    (ROOT / "includes" / "header.html").write_text(nav("").strip() + "\n", encoding="utf-8")
    print("Generated portfolio pages.")


if __name__ == "__main__":
    main()
