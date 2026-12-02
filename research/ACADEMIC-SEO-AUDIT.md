# Academic SEO / GEO Audit Report

Date: 2026-12-02  
Site: https://sivabayyavarapu.com/

## Before

### Publication coverage
- 9 research detail pages on the homepage.
- Missing verified IEEE records:
  - SLA-Aware Scheduling with Slack-Weighted Prioritization... (DOI `10.1109/aic70896.2026.11717059`)
  - Adaptive Load Balancing for Multi-Tier LLM Inference... (DOI `10.1109/SoutheastCon63549.2026.11476301`)
  - Distributed Adaptive Speculative Decoding... (DOI `10.1109/isdfs69419.2026.11459120`)
- Missing pages later confirmed by author as published:
  - AINTMA (AICCoNS 2026 Best Paper; author manuscript arXiv:2607.20452)
  - Autonomous Intelligent Agents for Natural-Language-Driven Web Execution (author manuscript arXiv:2605.15281)

### Research page depth
- Pages mainly contained abstract + one citation block.
- Missing structured problem / contributions / methodology / findings / scope / limitations sections.
- Keywords and related-publication hubs were thin or absent.
- Authorized PDFs were not linked where available (for example Service Health Engineering arXiv PDF).

### Metadata and crawlability
- Highwire `citation_*` tags existed but often lacked pagination, PDF URL, and precise dates.
- ScholarlyArticle JSON-LD existed, but Person/ORCID identity was incomplete on many pages.
- `robots.txt` allowed all crawlers, but did not explicitly document common AI crawlers.
- `sitemap.xml` omitted topic hubs, several research URLs, and `llms.txt`.
- No research index page or topic hubs.
- Citation UX: BibTeX download + one generic copy button; no IEEE/APA copy blocks.

### External identity gaps (unresolved)
- ORCID works list was incomplete relative to Crossref/IEEE/arXiv records.
- Google Scholar fetch was rate-limited during the audit (`429`); Scholar profile URL remains linked.
- Public code/dataset URLs were not found for papers that mention reproducibility releases.

## After

### Publication completeness
- 14 research pages total, all labeled **Published** per author confirmation and Scholar intent.
- Existing publication URLs preserved.
- AINTMA and the autonomous web-execution paper currently link author manuscripts on arXiv pending publisher DOI confirmation.

### Research page enhancement
Each research page now includes:
- Original abstract (preserved / sourced from prior page or verified record)
- Research problem, technical contributions, methodology, experimental findings
- Relevance to related research, scope, limitations
- Keywords
- Resources (DOI/IEEE/arXiv/PDF when available)
- Related publications and technical articles
- Links into topic hubs
- IEEE, APA, and BibTeX citation blocks with copy buttons

### Research topic hubs
Created:
- `/research/topics/asynchronous-ai-agents-mcp.html`
- `/research/topics/distributed-systems-reliability-aiops.html`
- `/research/topics/trustworthy-ai-agent-identity-governance.html`
- `/research/topics/multi-tenant-cloud-orchestration.html`

Also added:
- `/research/index.html` research directory
- Homepage topic strip and full publication list with status labels

### Academic metadata
- Validated/extended Google Scholar Highwire tags (`citation_title`, authors, date, venue, DOI, publisher, language, abstract HTML URL, first/last page when known, PDF URL when authorized).
- ScholarlyArticle JSON-LD per publication with authors, venue, DOI identifier, pagination, sameAs, and encoding when PDF exists.
- Person JSON-LD with ORCID on each publication page.
- Canonical URLs retained as `https://sivabayyavarapu.com/research/<slug>.html`.

### Search accessibility
- Updated `robots.txt` to allow major academic/search/AI crawlers and point to the sitemap.
- Expanded `sitemap.xml` for all research pages, topic hubs, research index, and `llms.txt`.
- Added descriptive `llms.txt` research directory (not a ranking claim).
- All research content remains static HTML.

### Citation usability
- BibTeX download preserved and regenerated for all records.
- IEEE and APA citations added with copy functionality.
- Official DOI / arXiv links included and matched to verified records.

## Changed files

### New
- `research/index.html`
- `research/inventory.json`
- `research/sla-aware-scheduling.html`
- `research/adaptive-llm-inference-routing.html`
- `research/distributed-adaptive-speculative-decoding.html`
- `research/aintma-agentic-test-management.html`
- `research/autonomous-web-execution-agents.html`
- `research/citations/sla-aware-scheduling.bib`
- `research/citations/adaptive-llm-inference-routing.bib`
- `research/citations/distributed-adaptive-speculative-decoding.bib`
- `research/citations/aintma-agentic-test-management.bib`
- `research/citations/autonomous-web-execution-agents.bib`
- `research/topics/asynchronous-ai-agents-mcp.html`
- `research/topics/distributed-systems-reliability-aiops.html`
- `research/topics/trustworthy-ai-agent-identity-governance.html`
- `research/topics/multi-tenant-cloud-orchestration.html`
- `llms.txt`
- `scripts/generate_research_seo.py`
- `research/ACADEMIC-SEO-AUDIT.md`

### Updated
- All previously existing `research/*.html` pages
- Corresponding `research/citations/*.bib` files
- `index.html`
- `includes/header.html`
- `assets/styles.css`
- `assets/site.js`
- `robots.txt`
- `sitemap.xml`

## Remaining gaps / unresolved issues

1. **ORCID sync**: ORCID still appears incomplete versus Crossref/IEEE/arXiv. This must be updated in ORCID by the author; the website cannot fix upstream ORCID completeness.
2. **Google Scholar live scrape**: Scholar returned HTTP 429 during audit. Profile link is present; re-check indexing after crawl/recrawl.
3. **arXiv as canonical record**: Per author direction, AINTMA (`arXiv:2607.20452`) and the autonomous web-execution paper (`arXiv:2605.15281`) use arXiv as the citable publication record. Google Scholar could not be scraped live (captcha/sorry page).
4. **Code/dataset URLs**: LLMDebug and DASD claim reproducibility releases, but no public repository URLs were verified. Pages note this instead of inventing links.
5. **Historical thesis**: 2010 Zenodo thesis (`10.5281/zenodo.18638209`) is verified but intentionally not added to the current research portfolio list.
6. **Publisher PDF paywalls**: Most IEEE PDFs are not openly hostable here; only authorized arXiv PDFs are linked.
7. **Pagination**: QPAIN pagination was not confirmed from Crossref during a rate-limit window; DOI and venue are present.

## Internal discoverability check

Every research page is linked from:
- Homepage `#publications`
- `/research/`
- At least one topic hub
- Related-publication sections on peer pages where applicable

Navigation now points Research to `/research/`.
