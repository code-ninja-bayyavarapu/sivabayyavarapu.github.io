#!/usr/bin/env python3
"""Generate multi-page portfolio HTML from data/*.json. Research pages stay separate."""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ASSET_V = "home14"


def load(name: str):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def esc(s: str | None) -> str:
    return html.escape(s or "", quote=True)


def text(s: str | None) -> str:
    return html.escape(s or "", quote=False)


def link_or_text(label: str, href: str | None) -> str:
    if href:
        return f'<a href="{esc(href)}" target="_blank" rel="noopener noreferrer">{text(label)}</a>'
    return text(label)


def paragraphs(raw: str) -> str:
    parts = [p.strip() for p in (raw or "").split("\n\n") if p.strip()]
    return "".join(f'<p class="intro-text">{text(p)}</p>' for p in parts)


def nav(active: str, depth: int = 0) -> str:
    items = [
        ("/", "Home", "home"),
        ("/research/", "Research", "research"),
        ("/experience/", "Experience", "experience"),
        ("/service/", "Service", "service"),
        ("/speaking/", "Speaking", "speaking"),
        ("/recognition/", "Recognition", "recognition"),
        ("/articles/", "Articles & Media", "articles"),
    ]
    primary = []
    for href, label, key in items:
        cls = ' class="is-active"' if key == active else ""
        aria = ' aria-current="page"' if key == active else ""
        primary.append(f'<a href="{href}"{cls}{aria}>{label}</a>')
    return f"""
  <div class="wrap topbar-inner">
    <a class="brand brand-mark" href="/">Siva Bayyavarapu</a>
    <nav class="main-nav" aria-label="Primary navigation">
      {''.join(primary)}
    </nav>
    <button class="theme-toggle" type="button" aria-label="Toggle color theme" title="Toggle color theme"></button>
    <button class="nav-toggle" type="button" aria-label="Open menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>"""


def sidebar(profile: dict) -> str:
    creds = (
        f'<a href="{esc(profile["credentials"][0]["href"])}" target="_blank" rel="noopener noreferrer">BCS Fellow</a>'
        " · "
        f'<a href="{esc(profile["credentials"][1]["href"])}" target="_blank" rel="noopener noreferrer">IEEE Senior Member</a>'
    )
    profiles = "".join(
        f'<li><a href="{esc(p["href"])}" target="_blank" rel="me noopener noreferrer">{text(p["label"])}</a></li>'
        for p in profile["profiles"]
    )
    profiles += (
        '<li><a href="/contact/">Contact</a></li>'
    )
    m = profile["mentorship"]
    return f"""
    <aside class="profile-sidebar" aria-label="Professional profile">
      <img class="sidebar-photo" src="{esc(profile["photo"])}" alt="Portrait of {text(profile["short_name"])}" width="160" height="160" />
      <div class="sidebar-copy">
        <p class="sidebar-name">{text(profile.get("sidebar_name", profile["short_name"]))}</p>
        <p class="sidebar-role">{text(profile["role"])}</p>
        <p class="sidebar-creds">{creds}</p>
        <p class="sidebar-affiliation"><a href="{esc(profile["affiliation"]["href"])}" target="_blank" rel="noopener noreferrer">{text(profile["affiliation"]["label"])}</a></p>
        <p class="sidebar-location">{text(profile["location"])}</p>
        <ul class="sidebar-profiles">{profiles}</ul>
        <div class="sidebar-mentor">
          <a class="sidebar-mentor-title" href="{esc(m["cert_href"])}" target="_blank" rel="noopener noreferrer">{text(m["title"])}<span>{text(m["subtitle"])}</span></a>
          <a class="sidebar-book" href="{esc(m["book_href"])}" target="_blank" rel="noopener noreferrer">{text(m["book_label"])}</a>
        </div>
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


def photo_carousel(
    items: list[dict],
    label: str = "Photo gallery",
    heading: str | None = None,
) -> str:
    if not items:
        return ""
    slides = "".join(
        f"""<figure class="gallery-slide">
          <img src="{esc(item["src"])}" alt="{text(item["alt"])}" loading="lazy" width="960" height="640" />
          <figcaption>{text(item["caption"])}</figcaption>
        </figure>"""
        for item in items
    )
    title = f'<h3 class="gallery-heading">{text(heading)}</h3>' if heading else ""
    return f"""{title}<div class="gallery-carousel" data-gallery data-autoplay="5000" aria-roledescription="carousel" aria-label="{esc(label)}">
          <div class="gallery-frame">
            <div class="gallery-viewport">
              <div class="gallery-track">{slides}</div>
            </div>
            <button class="gallery-nav gallery-prev" type="button" aria-label="Previous photo">‹</button>
            <button class="gallery-nav gallery-next" type="button" aria-label="Next photo">›</button>
          </div>
          <div class="gallery-toolbar">
            <p class="gallery-status">1 / {len(items)}</p>
            <div class="gallery-dots" role="tablist" aria-label="{esc(label)} controls"></div>
          </div>
        </div>"""


def build_home(profile, home, articles) -> str:
    featured_articles = "".join(
        f"""<li>
          <a href="{esc(a["href"])}" target="_blank" rel="noopener noreferrer">{text(a["title"])}</a>
          <span class="meta">{text(a["source"])}</span>
        </li>"""
        for a in home.get("featured_articles", [])
    )
    highlights = "".join(
        f"""<li>
          <a href="{esc(h["href"])}"{" target=\"_blank\" rel=\"noopener noreferrer\"" if str(h.get("href", "")).startswith("http") else ""}>{text(h["label"])}</a>
          <span class="meta">{text(h["detail"])}</span>
        </li>"""
        for h in home.get("recent_highlights", [])
    )
    about_html = paragraphs(profile["about"])
    content = f"""
        <section class="content-section" id="about">
          <h1>About</h1>
          {about_html}
        </section>
        <section class="content-section">
          <h2>Research</h2>
          <p class="intro-text">{text(home["research_overview"])}</p>
          <p class="section-cta"><a class="section-link" href="/research/">View research and publications</a></p>
        </section>
        <section class="content-section">
          <h2>Professional Leadership</h2>
          <p class="intro-text">{text(home["leadership_overview"])}</p>
          <p class="section-cta"><a class="section-link" href="/service/">View professional service</a></p>
        </section>
        <section class="content-section">
          <h2>Recent Highlights</h2>
          <ul class="feature-list">{highlights}</ul>
        </section>
        <section class="content-section">
          <h2>Articles &amp; Media</h2>
          <ul class="feature-list">{featured_articles}</ul>
          <p class="section-cta"><a class="section-link" href="/articles/">View articles and media</a></p>
        </section>
"""
    person_ld = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": profile["full_name"],
        "alternateName": [profile["short_name"], profile.get("sidebar_name", profile["short_name"])],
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
        title="Siva Bayyavarapu | Lead Software Engineer and Researcher",
        description="Lead Software Engineer at Docusign. Research, IEEE standards work, and mentoring in enterprise software and AI.",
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
            highlights = "<ul>" + "".join(f"<li>{text(h)}</li>" for h in job["highlights"]) + "</ul>"
        logo = ""
        if job.get("logo"):
            logo = (
                f'<div class="company-mark"><img src="{esc(job["logo"])}" alt="{text(job["org"])} logo" '
                f'width="56" height="56" loading="lazy" /></div>'
            )
        blocks.append(
            f"""<article class="experience-item experience-with-logo">
            {logo}
            <div class="experience-copy">
              <div class="experience-head"><h2>{text(job["org"])}</h2><time>{text(job["period"])}</time></div>
              <p class="meta">{text(job["title"])}</p>
              <p>{text(job["summary"])}</p>
              {highlights}
            </div>
          </article>"""
        )
    content = f"""
        <header class="page-intro"><h1>Experience</h1></header>
        <div class="stack-list">{''.join(blocks)}</div>
"""
    return page_shell(
        title="Experience | Siva Bayyavarapu",
        description="Professional experience across Docusign, Salesforce, and earlier engineering roles.",
        canonical="https://sivabayyavarapu.com/experience/",
        active="experience",
        content=content,
        profile=profile,
        depth=1,
    )


def build_service(profile, service) -> str:
    m = profile["mentorship"]
    standards = "".join(
        f"""<article class="list-card">
          <h3>{link_or_text(s["role"] + ", " + s["body"], s.get("href"))}</h3>
          <p class="meta">{text(s["organization"])} · {text(s["period"])}</p>
          <p>{text(s["description"])}</p>
        </article>"""
        for s in service["standards"]
    )
    def role_note(item: dict) -> str:
        note = (item.get("description") or "").strip()
        return f'<p class="role-note">{text(note)}</p>' if note else ""

    society = "".join(
        f"<li><strong>{text(s['role'])}</strong>, {link_or_text(s['organization'], s.get('href'))} <span class=\"meta\">({text(s['period'])})</span>{role_note(s)}</li>"
        for s in service["society_leadership"]
    )
    def venue_tile(label: str, href: str | None, role: str | None = None) -> str:
        if label.endswith(")") and " (" in label:
            short, full = label[:-1].rsplit(" (", 1)
        else:
            short, full = label, ""
        parts = [f'<span class="service-tile-name">{text(short)}</span>']
        if full:
            parts.append(f'<span class="service-tile-sub">{text(full)}</span>')
        if role:
            parts.append(f'<span class="service-tile-role">{text(role)}</span>')
        inner = "".join(parts)
        if href:
            return f'<li><a class="service-tile is-link" href="{esc(href)}" target="_blank" rel="noopener noreferrer">{inner}</a></li>'
        return f'<li><div class="service-tile">{inner}</div></li>'

    chair_tiles = "".join(
        venue_tile(r["conference"], r.get("href"), r["role"])
        for r in service["chair_appointments"]
    )
    tpc_tiles = "".join(
        venue_tile(r["name"], r.get("href"), None if r["role"] == "TPC Member" else r["role"])
        for r in service["tpc"]
    )
    journal_rows = [
        [text(r["journal"]), text(r["publisher"]), text(r["role"])]
        for r in service["journal_review"]
    ]
    conf_rev = "".join(f"<li>{text(r['venue'])}</li>" for r in service["conference_review"])
    judging = "".join(
        f"<li><strong>{text(j['role'])}</strong>, {link_or_text(j['activity'], j.get('href'))}{role_note(j)}</li>"
        for j in service["judging"]
    )
    content = f"""
        <header class="page-intro"><h1>Professional service</h1></header>
        <section class="content-section"><h2>Standards Development</h2><div class="stack-list">{standards}</div></section>
        <section class="content-section"><h2>Professional Society Leadership</h2><ul class="plain-list">{society}</ul></section>
        <section class="content-section"><h2>Conference Leadership</h2>
        <ul class="service-tiles">{chair_tiles}</ul></section>
        <section class="content-section"><h2>Technical Program Committees</h2>
        <ul class="service-chips">{tpc_tiles}</ul></section>
        <section class="content-section"><h2>Journal Peer Review</h2>
          <p class="intro-text">I regularly review research papers in software engineering, artificial intelligence, distributed systems, and cloud computing. See also my <a href="{esc(next(p["href"] for p in profile["profiles"] if p["label"] == "Web of Science"))}" target="_blank" rel="noopener noreferrer">Web of Science researcher profile</a>.</p>
        {table(["Journal", "Publisher", "Role"], journal_rows)}</section>
        <section class="content-section"><h2>Conference Peer Review</h2><ul class="compact-columns">{conf_rev}</ul></section>
        <section class="content-section"><h2>Judging</h2><ul class="plain-list">{judging}</ul></section>
        <section class="content-section" id="mentorship-community"><h2>Mentorship and Community Service</h2>
          <p class="intro-text">I enjoy mentoring engineers and sharing what I've learned throughout my career. Through ADPList and professional communities, I meet people at different stages of their careers and learn from their experiences as well.</p>
          <ul class="plain-list">
            <li><a href="{esc(m["book_href"])}" target="_blank" rel="noopener noreferrer">ADPList mentoring</a><p class="role-note">I meet engineers one-on-one to talk through architecture choices, delivery practices, and career next steps.</p></li>
            <li><a href="https://www.score.org/in/indianapolis/mentors/siva-rama-krishna-varma-bayyavarapu/" target="_blank" rel="noopener noreferrer">SCORE Indianapolis mentor</a><p class="role-note">I advise small-business and nonprofit leaders on practical technology decisions.</p></li>
            <li>IEEE Central Indiana STEM Exploration Day<p class="role-note">I volunteer at section STEM outreach events for students at the children's museum.</p></li>
            <li>Organizer, <a href="https://spectrum.ieee.org/ieee-industry-experts-webinar" target="_blank" rel="noopener noreferrer">IEEE Computer Society Central Indiana Tech Talk Series</a><p class="role-note">I schedule speakers and host the webinar series for engineers and students across the region.</p></li>
          </ul>
          {photo_carousel([
              {
                  "src": "/assets/pics/recognition/cis-leadership-service-award.jpg",
                  "alt": "Receiving the IEEE Central Indiana Section Volunteer Leadership Appreciation plaque",
                  "caption": "Receiving the IEEE Central Indiana Section Volunteer Leadership Appreciation plaque for serving as SAC Chair, initiating the annual SAC meeting, and bringing student chapters together",
              },
              {
                  "src": "/assets/pics/community/cis-annual-awards.jpg",
                  "alt": "Presenting the Outstanding Student Award at the IEEE Central Indiana Section annual awards banquet",
                  "caption": "Presenting the Outstanding Student Award at the IEEE Central Indiana Section annual awards banquet",
              },
              {
                  "src": "/assets/pics/recognition/cis-awards-recognition.jpg",
                  "alt": "At the IEEE Central Indiana Section annual awards banquet beside the IEEE USA banner",
                  "caption": "IEEE Central Indiana Section annual awards banquet",
              },
              {
                  "src": "/assets/pics/community/stem-exploration-day.jpg",
                  "alt": "IEEE Central Indiana STEM Exploration Day at the children's museum",
                  "caption": "IEEE Central Indiana STEM Exploration Day at the children's museum",
              },
              {
                  "src": "/assets/pics/community/ieee-sac-group.jpg",
                  "alt": "IEEE Central Indiana Section annual Student Activities Committee meeting",
                  "caption": "IEEE Central Indiana Section annual Student Activities Committee meeting",
              },
          ], "Community service photos", heading="From the community")}
        </section>
"""
    return page_shell(
        title="Professional Service | Siva Bayyavarapu",
        description="IEEE standards work, society roles, conference chairs, TPC service, peer review, judging, and mentorship.",
        canonical="https://sivabayyavarapu.com/service/",
        active="service",
        content=content,
        profile=profile,
        depth=1,
    )


def build_speaking(profile, speaking) -> str:
    def items(rows):
        out = []
        for r in rows:
            actions = ""
            if r.get("href"):
                actions = f'<p class="actions">{link_or_text("Event details", r.get("href"))}</p>'
            out.append(
                f"""<article class="list-card">
              <h3>{text(r["title"])}</h3>
              <p class="meta">{text(r["type"])} · {text(r["event"])} · {text(r["year"])}</p>
              {actions}
            </article>"""
            )
        return "".join(out)

    content = f"""
        <header class="page-intro"><h1>Speaking</h1></header>
        <section class="content-section"><h2>Keynotes</h2><div class="stack-list">{items(speaking["keynotes"])}</div></section>
        <section class="content-section"><h2>Invited Talks</h2><div class="stack-list">{items(speaking["invited_talks"])}</div></section>
        <section class="content-section"><h2>Events</h2>
          {photo_carousel([
              {
                  "src": "/assets/pics/speaking/iri-conference-presentation.jpg",
                  "alt": "Presenting a paper at the IEEE IRI conference",
                  "caption": "Presenting at IEEE IRI conference",
              },
              {
                  "src": "/assets/pics/community/acm-fremont-chapter.jpg",
                  "alt": "Tech talk at ACM Fremont Chapter",
                  "caption": "Tech talk at ACM Fremont Chapter",
              },
              {
                  "src": "/assets/pics/community/ieee-sac-panel.jpg",
                  "alt": "Panel member at the IEEE Central Indiana Student Activities annual meeting",
                  "caption": "Panel member at the IEEE Central Indiana Student Activities annual meeting",
              },
          ], "Speaking event photos", heading="From recent talks")}
        </section>
"""
    return page_shell(
        title="Speaking | Siva Bayyavarapu",
        description="Keynotes, invited talks, and technical presentations.",
        canonical="https://sivabayyavarapu.com/speaking/",
        active="speaking",
        content=content,
        profile=profile,
        depth=1,
    )


def build_recognition(profile, recognition) -> str:
    def bullets(rows):
        out = []
        for r in rows:
            label = r["title"]
            org = r.get("organization", "")
            detail = r.get("detail") or r.get("year") or ""
            line = f"{label}, {org}"
            if detail:
                line += f" ({detail})"
            out.append(f"<li>{link_or_text(line, r.get('href'))}</li>")
        return "".join(out)

    content = f"""
        <header class="page-intro"><h1>Honors and recognition</h1></header>
        <section class="content-section"><h2>Fellowships</h2><ul class="plain-list">{bullets(recognition["fellowships"])}</ul></section>
        <section class="content-section"><h2>Professional grades</h2><ul class="plain-list">{bullets(recognition["professional_grades"])}</ul></section>
        <section class="content-section"><h2>Research awards</h2><ul class="plain-list">{bullets(recognition["research_awards"])}</ul></section>
        <section class="content-section"><h2>Mentorship recognition</h2><ul class="plain-list">{bullets(recognition["mentorship_recognition"])}</ul></section>
"""
    return page_shell(
        title="Honors and Recognition | Siva Bayyavarapu",
        description="Fellowships, awards, and professional recognition.",
        canonical="https://sivabayyavarapu.com/recognition/",
        active="recognition",
        content=content,
        profile=profile,
        depth=1,
    )


def build_articles(profile, articles) -> str:
    authored = [a for a in articles if a.get("kind") == "article"]
    interviews = [a for a in articles if a.get("kind") == "interview"]
    media = [a for a in articles if a.get("kind") == "media"]

    def cards(rows, link_label: str):
        return "".join(
            f"""<article class="list-card">
          <h2><a href="{esc(a["href"])}" target="_blank" rel="noopener noreferrer">{text(a["title"])}</a></h2>
          <p class="meta">{text(a["source"])} · {text(a["detail"])}</p>
          <p>{text(a["summary"])}</p>
          <p class="actions"><a href="{esc(a["href"])}" target="_blank" rel="noopener noreferrer">{link_label}</a>
          {f' · <a href="{esc(a["details_href"])}">Details</a>' if a.get("details_href") else ""}</p>
        </article>"""
            for a in rows
        )

    media_section = ""
    if media:
        media_section = f"""
        <section class="content-section"><h2>Media Coverage</h2><div class="stack-list">{cards(media, "Coverage")}</div></section>"""

    content = f"""
        <header class="page-intro"><h1>Articles &amp; Media</h1></header>
        <section class="content-section"><h2>Technical Articles</h2><div class="stack-list">{cards(authored, "Publication")}</div></section>
        <section class="content-section"><h2>Interviews &amp; Profiles</h2><div class="stack-list">{cards(interviews, "Profile")}</div></section>{media_section}
"""
    return page_shell(
        title="Articles & Media | Siva Bayyavarapu",
        description="Technical articles, interviews, and media coverage.",
        canonical="https://sivabayyavarapu.com/articles/",
        active="articles",
        content=content,
        profile=profile,
        depth=1,
    )


def build_mentorship(profile) -> str:
    # Keep the indexed URL, but fold mentorship into Professional Service.
    return """<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Mentorship | Siva Bayyavarapu</title>
    <meta name="robots" content="noindex,follow" />
    <link rel="canonical" href="https://sivabayyavarapu.com/service/#mentorship-community" />
    <meta http-equiv="refresh" content="0; url=/service/#mentorship-community" />
    <script>location.replace("/service/#mentorship-community");</script>
  </head>
  <body>
    <p>Mentorship is part of <a href="/service/#mentorship-community">Professional Service</a>.</p>
  </body>
</html>
"""


def build_contact(profile) -> str:
    m = profile["mentorship"]
    content = f"""
        <header class="page-intro"><h1>Contact</h1>
        <p class="intro-text">Feel free to reach out if you'd like to discuss research, collaborate on a project, or invite me to speak at an event.</p></header>
        <section class="content-section">
          <p>Email: <a href="mailto:{esc(profile["email"])}">{text(profile["email"])}</a></p>
          <p>For mentorship, you can <a href="{esc(m["book_href"])}" target="_blank" rel="noopener noreferrer">book a session through ADPList</a>.</p>
        </section>
"""
    return page_shell(
        title="Contact | Siva Bayyavarapu",
        description="Contact Siva Bayyavarapu.",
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

    (ROOT / "includes" / "header.html").write_text(nav("").strip() + "\n", encoding="utf-8")
    print("Generated portfolio pages.")


if __name__ == "__main__":
    main()
