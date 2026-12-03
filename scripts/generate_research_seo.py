#!/usr/bin/env python3
"""Generate enhanced research publication pages from verified scholarly records."""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"
CITATIONS = RESEARCH / "citations"
TOPICS = RESEARCH / "topics"

PERSON = {
    "name": "Siva Rama Krishna Varma Bayyavarapu",
    "alternateName": "Siva Bayyavarapu",
    "url": "https://sivabayyavarapu.com/",
    "orcid": "https://orcid.org/0009-0003-7695-4492",
    "scholar": "https://scholar.google.com/citations?user=17U7u84AAAAJ&hl=en",
    "email": "siva.bayyavarapu@ieee.org",
}

# Verified publication records. Abstracts and findings are taken from publisher/
# arXiv/Semantic Scholar records already mirrored on existing pages or indexes.
PUBLICATIONS = [
    {
        "slug": "ai-code-generation-hitl-workflow",
        "status": "Published",
        "record_label": "BCS magazine article",
        "status_note": "ITNOW (BCS / Oxford University Press); publisher abstract available; full text may require subscription",
        "findings_heading": "Key insights",
        "title": "AI Code Generation: How to Build a Human-in-the-Loop Workflow",
        "short_title": "AI Code Generation: How to Build a Human-in-the-Loop Workflow",
        "authors": ["Siva Bayyavarapu"],
        "venue_type": "journal",
        "venue": "ITNOW",
        "venue_short": "ITNOW",
        "publisher": "Oxford University Press",
        "date": "Winter 2026",
        "date_iso": "2026-11-18",
        "pages": "58-59",
        "doi": "10.1093/itnow/bwag125",
        "same_as": [
            "https://doi.org/10.1093/itnow/bwag125",
            "https://academic.oup.com/itnow/article-abstract/68/4/58/9090191",
        ],
        "keywords": [
            "AI code generation",
            "human-in-the-loop",
            "software engineering workflow",
            "trustworthy AI",
            "developer productivity",
            "enterprise software",
        ],
        "abstract": "The goal of human-in-the-loop development is not to slow AI down. Rather, Siva Bayyavarapu FBCS, Lead Engineer, Docusign Inc, explains why the goal is to achieve trustworthy acceleration.",
        "problem": "Teams adopting AI code generation need ways to keep human judgment in the loop so delivery can accelerate without sacrificing trustworthiness.",
        "contributions": [
            "Frames human-in-the-loop AI code generation as a route to trustworthy acceleration rather than slower delivery.",
        ],
        "methodology": "Professional magazine article published in ITNOW (BCS, The Chartered Institute for IT) via Oxford University Press. Full-text access is controlled by the publisher; only the publisher abstract is used on this site.",
        "findings": "The publisher abstract states that the goal of human-in-the-loop development is trustworthy acceleration, not slowing AI down.",
        "related_research": "Connects to site work on trustworthy AI, policy-compliant multi-agent systems, and governed enterprise AI practice.",
        "scope": "A short BCS ITNOW magazine article (pp. 58–59). It is not classified here as a peer-reviewed conference or journal research paper.",
        "limitations": "Full article text is publisher-restricted. This page uses only verified bibliographic metadata and the publicly available publisher abstract, and does not reconstruct unpublished technical detail.",
        "resources": [
            {"label": "Official publisher abstract (Oxford Academic)", "href": "https://academic.oup.com/itnow/article-abstract/68/4/58/9090191"},
            {"label": "DOI record", "href": "https://doi.org/10.1093/itnow/bwag125"},
        ],
        "related_pubs": [
            "policy-compliant-multi-agent-orchestration",
            "tbivl-identity-verification",
            "event-correlated-mcp-agents",
            "service-health-engineering",
        ],
        "related_articles": [
            {"label": "Four Gates for Enterprise AI", "href": "https://www.computer.org/publications/tech-news/trends/four-gates-for-enterprise-ai"},
        ],
        "topics": [
            "trustworthy-ai-agent-identity-governance",
        ],
        "ieee_cite": 'S. Bayyavarapu, "AI Code Generation: How to Build a Human-in-the-Loop Workflow," ITNOW, vol. 68, no. 4, pp. 58-59, Winter 2026, doi: 10.1093/itnow/bwag125.',
        "apa_cite": "Bayyavarapu, S. (2026). AI code generation: How to build a human-in-the-loop workflow. ITNOW, 68(4), 58-59. https://doi.org/10.1093/itnow/bwag125",
        "bibtex_key": "bayyavarapu2026aitnowhitl",
        "bibtex_type": "article",
        "bibtex_fields": {
            "author": "Bayyavarapu, Siva",
            "title": "AI Code Generation: How to Build a Human-in-the-Loop Workflow",
            "journal": "ITNOW",
            "year": "2026",
            "volume": "68",
            "number": "4",
            "pages": "58--59",
            "publisher": "Oxford University Press",
            "doi": "10.1093/itnow/bwag125",
            "url": "https://doi.org/10.1093/itnow/bwag125",
            "note": "BCS, The Chartered Institute for IT; Winter 2026",
        },
        "description": "BCS ITNOW article on human-in-the-loop AI code generation and trustworthy acceleration.",
    },
    {
        "slug": "service-health-engineering",
        "status": "Published",
        "record_label": "IEEE published",
        "status_note": "IEEE Reliability Magazine; authorized PDF on arXiv",
        "findings_heading": "Key Insights and Practical Implications",
        "title": "Service Health Engineering for Distributed Systems",
        "short_title": "Service Health Engineering for Distributed Systems",
        "authors": ["Siva Rama Krishna Varma Bayyavarapu"],
        "venue_type": "journal",
        "venue": "IEEE Reliability Magazine",
        "venue_short": "IEEE Reliability Magazine",
        "date": "2026",
        "date_iso": "2026",
        "pages": "1-8",
        "doi": "10.1109/MRL.2026.3727928",
        "same_as": [
            "https://doi.org/10.1109/MRL.2026.3727928",
            "https://arxiv.org/abs/2609.08020",
        ],
        "pdf": "https://arxiv.org/pdf/2609.08020",
        "keywords": [
            "service health engineering",
            "distributed systems reliability",
            "SLO",
            "MTTD",
            "MTTR",
            "observability",
            "asynchronous workflows",
            "AI-assisted operations",
        ],
        "abstract": "Distributed systems support many critical business workflows, but service health is often judged through component dashboards rather than through end-to-end user outcomes. This article presents service health engineering as a practical reliability discipline that connects telemetry, workflow completion, dependency behavior, operational readiness, and recovery validation. Using a document approval workflow as a running example, it describes how service promises, service-level indicators and objectives, watchdogs, incident measures, resiliency testing, and weekly service-health reviews can reveal silent failures and stranded asynchronous work. It also presents a human-reviewed, AI-assisted reporting architecture for assembling service-health evidence without making AI an autonomous decision-maker. The approach brings established reliability practices together around whether user journeys complete as promised.",
        "problem": "Component-level dashboards can report healthy services while asynchronous user journeys stall, silently fail, or violate journey-level promises. Reliability practice is often fragmented across telemetry, incident process, and recovery validation rather than organized around end-to-end outcomes.",
        "contributions": [
            "Frames service health engineering as a practical reliability discipline centered on end-to-end user-journey promises.",
            "Connects service promises, SLIs/SLOs, watchdogs, incident measures, resiliency testing, and weekly service-health reviews.",
            "Describes a human-reviewed, AI-assisted reporting architecture that assembles evidence without treating AI as an autonomous decision-maker.",
        ],
        "methodology": "The article uses a document approval workflow as a running example and organizes reliability practice across user journey experience, API/contract behavior, back-end workflow completion, dependency behavior, and operational readiness/recovery paths. It synthesizes established SRE practices around journey completion rather than introducing a new experimental benchmark suite.",
        "findings": "The article argues that journey-level signals, watchdogs for stranded asynchronous work, MTTD/MTTR/customer-impact measures, resiliency validation, and recurring service-health reviews can expose failures that component dashboards miss. AI is positioned as an evidence-assembly aid under human review, not as an autonomous operator.",
        "related_research": "Builds on site reliability engineering practice for SLOs, operational reviews, and resiliency validation, and applies those practices to asynchronous distributed workflows where work can stall without an obvious component-level outage.",
        "scope": "A practice-oriented reliability article illustrated with a document approval workflow. It is not a controlled multi-system empirical study and does not claim universal quantitative improvement across all enterprise domains.",
        "limitations": "The guidance is grounded in operational practice and a running example rather than a large multi-organization controlled trial. Teams still need to adapt SLIs, watchdogs, and review cadences to their own architectures and risk posture.",
        "resources": [
            {"label": "Author preprint (arXiv PDF)", "href": "https://arxiv.org/pdf/2609.08020"},
            {"label": "arXiv abstract", "href": "https://arxiv.org/abs/2609.08020"},
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/MRL.2026.3727928"},
        ],
        "related_pubs": [
            "sla-aware-incident-routing",
            "event-correlated-mcp-agents",
            "feature-platform-reliability",
            "llmdebug-microservices-root-cause-analysis",
        ],
        "related_articles": [
            {"label": "From Alerts to Autonomy: Event-Correlated Agent Frameworks", "href": "../blog/event-correlated-agent-framework.html"},
        ],
        "topics": [
            "distributed-systems-reliability-aiops",
            "asynchronous-ai-agents-mcp",
        ],
        "ieee_cite": 'S. R. K. V. Bayyavarapu, "Service Health Engineering for Distributed Systems," IEEE Reliability Magazine, pp. 1-8, 2026, doi: 10.1109/MRL.2026.3727928.',
        "apa_cite": "Bayyavarapu, S. R. K. V. (2026). Service health engineering for distributed systems. IEEE Reliability Magazine, 1-8. https://doi.org/10.1109/MRL.2026.3727928",
        "bibtex_key": "bayyavarapu2026servicehealth",
        "bibtex_type": "article",
        "bibtex_fields": {
            "author": "Bayyavarapu, Siva Rama Krishna Varma",
            "title": "Service Health Engineering for Distributed Systems",
            "journal": "IEEE Reliability Magazine",
            "year": "2026",
            "pages": "1--8",
            "publisher": "IEEE",
            "doi": "10.1109/MRL.2026.3727928",
            "url": "https://doi.org/10.1109/MRL.2026.3727928",
            "note": "Author preprint: arXiv:2609.08020",
        },
        "description": "Service health engineering as a practical reliability discipline connecting telemetry, workflow completion, dependency behavior, and recovery validation around end-to-end user journeys.",
    },
    {
        "slug": "event-correlated-mcp-agents",
        "status": "Published",
        "status_note": "IEEE IRI 2026",
        "title": "Event-Correlated MCP Agents for Asynchronous Enterprise Systems",
        "short_title": "Event-Correlated MCP Agents for Asynchronous Enterprise Systems",
        "authors": [
            "Siva Rama Krishna Varma Bayyavarapu",
            "Vishwanath Hiremath",
            "Vijayakumar Venganti",
        ],
        "venue_type": "conference",
        "venue": "2026 IEEE 27th International Conference on Information Reuse and Integration for Data Science (IRI)",
        "venue_short": "IEEE IRI 2026",
        "date": "2026-07",
        "date_iso": "2026-07",
        "pages": "6-10",
        "doi": "10.1109/IRI69576.2026.00011",
        "same_as": [
            "https://doi.org/10.1109/IRI69576.2026.00011",
            "https://ieeexplore.ieee.org/document/11676633",
        ],
        "pdf": None,
        "keywords": [
            "Model Context Protocol",
            "MCP agents",
            "event-driven architecture",
            "asynchronous orchestration",
            "enterprise integration",
            "SLA compliance",
            "resumable reasoning",
        ],
        "abstract": "Modern Model Context Protocol (MCP) agents are primarily designed around synchronous tool invocation models, assuming immediate response availability and short-lived execution cycles. However, enterprise systems operate in highly asynchronous, event-driven environments where operations span multiple services, external platforms, and delayed completion events. This architectural mismatch leads to lost context, duplicated execution, reduced SLA compliance, and fragile coupling between agents and enterprise infrastructure. This paper introduces an Event-Correlated MCP Agent architecture that enables agents to operate natively within asynchronous enterprise ecosystems. The proposed design externalizes intent publication, maintains correlation-aware execution context, and supports resumable reasoning triggered by distributed event streams. The framework incorporates deferred context reconciliation, SLA-aware recovery, and fault-isolated orchestration mechanisms. Discrete-event simulation of 500 workflows across four services with a 20% failure rate demonstrates a 90% reduction in blocking time, 13 percentage points higher SLA compliance, and higher modeled operational throughput under bounded concurrency assumptions compared with traditional synchronous tool-calling agents. The proposed architecture provides a scalable, enterprise-oriented foundation for adapting intelligent agents to asynchronous distributed systems.",
        "problem": "Synchronous MCP tool-calling assumptions conflict with asynchronous enterprise workflows that span services, platforms, and delayed completion events, causing lost context, duplicated work, and weaker SLA outcomes.",
        "contributions": [
            "Event-correlated MCP agent architecture for durable intent and correlation-aware execution context.",
            "Resumable reasoning triggered by distributed event streams with deferred context reconciliation.",
            "SLA-aware recovery and fault-isolated orchestration for asynchronous enterprise workflows.",
        ],
        "methodology": "Discrete-event simulation of 500 workflows across four services with a 20% failure rate, comparing the proposed asynchronous event-correlated design with traditional synchronous tool-calling agents under bounded concurrency assumptions.",
        "findings": "The reported simulation shows a 90% reduction in blocking time, 13 percentage points higher SLA compliance, and higher modeled operational throughput versus synchronous tool-calling agents under the stated assumptions.",
        "related_research": "Relates to event-driven enterprise integration, durable workflow orchestration, and emerging MCP/tool-calling agent designs that usually assume short-lived synchronous tool responses.",
        "scope": "Simulation-based evaluation of an architectural design for asynchronous MCP agents. Results are modeled under bounded concurrency and a defined failure rate rather than a full production multi-tenant deployment study.",
        "limitations": "Findings depend on the simulation model, failure assumptions, and concurrency bounds. Production integrations still require careful handling of idempotency, identity, and policy constraints across enterprise systems.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/IRI69576.2026.00011"},
            {"label": "IEEE Xplore record", "href": "https://ieeexplore.ieee.org/document/11676633"},
        ],
        "related_pubs": [
            "sla-aware-incident-routing",
            "policy-compliant-multi-agent-orchestration",
            "tbivl-identity-verification",
            "service-health-engineering",
        ],
        "related_articles": [
            {"label": "From Alerts to Autonomy: Event-Correlated Agent Frameworks", "href": "../blog/event-correlated-agent-framework.html"},
            {"label": "Enterprise SaaS Integrations", "href": "../blog/enterprise-saas-integrations.html"},
        ],
        "topics": [
            "asynchronous-ai-agents-mcp",
            "distributed-systems-reliability-aiops",
            "trustworthy-ai-agent-identity-governance",
        ],
        "ieee_cite": 'S. R. K. V. Bayyavarapu, V. Hiremath, and V. Venganti, "Event-Correlated MCP Agents for Asynchronous Enterprise Systems," in Proc. 2026 IEEE 27th Int. Conf. Information Reuse and Integration for Data Science (IRI), 2026, pp. 6-10, doi: 10.1109/IRI69576.2026.00011.',
        "apa_cite": "Bayyavarapu, S. R. K. V., Hiremath, V., & Venganti, V. (2026). Event-correlated MCP agents for asynchronous enterprise systems. In 2026 IEEE 27th International Conference on Information Reuse and Integration for Data Science (IRI) (pp. 6-10). IEEE. https://doi.org/10.1109/IRI69576.2026.00011",
        "bibtex_key": "bayyavarapu2026eventcorrelated",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Bayyavarapu, Siva Rama Krishna Varma and Hiremath, Vishwanath and Venganti, Vijayakumar",
            "title": "Event-Correlated {MCP} Agents for Asynchronous Enterprise Systems",
            "booktitle": "2026 IEEE 27th International Conference on Information Reuse and Integration for Data Science (IRI)",
            "year": "2026",
            "pages": "6--10",
            "publisher": "IEEE",
            "doi": "10.1109/IRI69576.2026.00011",
            "url": "https://doi.org/10.1109/IRI69576.2026.00011",
        },
        "description": "An event-correlated MCP agent architecture for durable context, resumable reasoning, and SLA-aware recovery across asynchronous enterprise systems.",
    },
    {
        "slug": "sla-aware-incident-routing",
        "status": "Published",
        "status_note": "IEEE IRI 2026",
        "title": "SLA-Aware Incident Detection and Alert Routing via MCP in Distributed Systems",
        "short_title": "SLA-Aware Incident Detection and Alert Routing via MCP",
        "authors": [
            "Siva Rama Krishna Varma Bayyavarapu",
            "Vijayakumar Venganti",
            "Vishwanath Hiremath",
        ],
        "venue_type": "conference",
        "venue": "2026 IEEE 27th International Conference on Information Reuse and Integration for Data Science (IRI)",
        "venue_short": "IEEE IRI 2026",
        "date": "2026-07",
        "date_iso": "2026-07",
        "pages": "1-5",
        "doi": "10.1109/IRI69576.2026.00010",
        "same_as": [
            "https://doi.org/10.1109/IRI69576.2026.00010",
            "https://ieeexplore.ieee.org/document/11676726",
        ],
        "pdf": None,
        "keywords": [
            "AIOps",
            "incident correlation",
            "SLA-aware routing",
            "Model Context Protocol",
            "CUSUM",
            "observability",
            "alert fatigue",
        ],
        "abstract": "Modern distributed systems generate large volumes of telemetry—metrics, logs, and traces—across interconnected services. In production operations, related failures often surface as fragmented alerts, making it difficult to separate high-impact incidents from background noise. Static threshold-based monitoring can produce excessive false alarms and delay incident triage. This paper presents a Service-Level Agreement (SLA)-aware approach to incident detection and alert routing that integrates three components: an incremental incident-grouping model based on temporal and tag similarity with per-event work O(K); SLA-weighted scoring and capacity-aware routing derived from a utility-based prioritization scheme; and adaptive anomaly detection using cumulative sum (CUSUM) with tunable false-positive control. The design is implemented as a Model Context Protocol (MCP)-based multi-agent pipeline for correlation, scoring, prioritization, and routing. Evaluation uses OpenTelemetry-style microservice telemetry across 30 runs with bootstrap 95% confidence intervals and non-parametric statistical tests, along with a public KPI benchmark. The MCP-Agent approach improves precision over static thresholding (0.171 versus 0.055) and F1 over tag-and-time grouping (0.282 versus 0.104), while maintaining a false-positive rate below the target budget of six alerts per hour. Scalability experiments spanning 10–200 services show sub-millisecond median latency and throughput above 1,800 events per second.",
        "problem": "Distributed telemetry produces fragmented alerts and static thresholds create noise, making it hard to prioritize incidents by service-level impact and operator capacity.",
        "contributions": [
            "Incremental incident grouping using temporal and tag similarity with O(K) per-event work.",
            "SLA-weighted scoring and capacity-aware alert routing.",
            "CUSUM-based adaptive anomaly detection with tunable false-positive control in an MCP multi-agent pipeline.",
        ],
        "methodology": "OpenTelemetry-style microservice telemetry evaluated across 30 runs with bootstrap 95% confidence intervals and non-parametric tests, plus a public KPI benchmark and scalability experiments from 10 to 200 services.",
        "findings": "Reported precision improves over static thresholding (0.171 vs 0.055) and F1 over tag-and-time grouping (0.282 vs 0.104), while keeping false positives below six alerts per hour. Scalability tests report sub-millisecond median latency and more than 1,800 events/sec throughput.",
        "related_research": "Connects AIOps incident correlation, adaptive anomaly detection, and MCP-based multi-agent pipelines for operations workflows.",
        "scope": "Controlled telemetry/benchmark evaluation of detection, scoring, and routing components rather than a longitudinal multi-organization production incident study.",
        "limitations": "Reported gains are relative to the evaluated baselines and telemetry settings. Absolute precision remains modest, reflecting the difficulty of noisy incident datasets, and production routing still depends on accurate SLA metadata and capacity models.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/IRI69576.2026.00010"},
            {"label": "IEEE Xplore record", "href": "https://ieeexplore.ieee.org/document/11676726"},
        ],
        "related_pubs": [
            "event-correlated-mcp-agents",
            "service-health-engineering",
            "llmdebug-microservices-root-cause-analysis",
            "sla-aware-scheduling",
        ],
        "related_articles": [
            {"label": "From Alerts to Autonomy: Event-Correlated Agent Frameworks", "href": "../blog/event-correlated-agent-framework.html"},
        ],
        "topics": [
            "distributed-systems-reliability-aiops",
            "asynchronous-ai-agents-mcp",
        ],
        "ieee_cite": 'S. R. K. V. Bayyavarapu, V. Venganti, and V. Hiremath, "SLA-Aware Incident Detection and Alert Routing via MCP in Distributed Systems," in Proc. 2026 IEEE 27th Int. Conf. Information Reuse and Integration for Data Science (IRI), 2026, pp. 1-5, doi: 10.1109/IRI69576.2026.00010.',
        "apa_cite": "Bayyavarapu, S. R. K. V., Venganti, V., & Hiremath, V. (2026). SLA-aware incident detection and alert routing via MCP in distributed systems. In 2026 IEEE 27th International Conference on Information Reuse and Integration for Data Science (IRI) (pp. 1-5). IEEE. https://doi.org/10.1109/IRI69576.2026.00010",
        "bibtex_key": "bayyavarapu2026slaincident",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Bayyavarapu, Siva Rama Krishna Varma and Venganti, Vijayakumar and Hiremath, Vishwanath",
            "title": "{SLA}-Aware Incident Detection and Alert Routing via {MCP} in Distributed Systems",
            "booktitle": "2026 IEEE 27th International Conference on Information Reuse and Integration for Data Science (IRI)",
            "year": "2026",
            "pages": "1--5",
            "publisher": "IEEE",
            "doi": "10.1109/IRI69576.2026.00010",
            "url": "https://doi.org/10.1109/IRI69576.2026.00010",
        },
        "description": "An MCP-based approach to incident correlation, adaptive anomaly detection, and SLA-aware alert routing across distributed systems.",
    },
    {
        "slug": "tbivl-identity-verification",
        "status": "Published",
        "status_note": "IEEE ICAISET 2026",
        "title": "TBIVL: A Unified Identity Verification Layer for Secure Agent-to-Service Context Exchange",
        "short_title": "TBIVL Identity Verification Layer",
        "authors": [
            "Siva Rama Krishna Varma Bayyavarapu",
            "Srinivasateja Songa",
            "Siva Prasad Nandi",
        ],
        "venue_type": "conference",
        "venue": "2026 International Conference on Artificial Intelligence, Systems, and Emerging Technologies (ICAISET)",
        "venue_short": "IEEE ICAISET 2026",
        "date": "2026-04-21",
        "date_iso": "2026-04-21",
        "pages": "1-7",
        "doi": "10.1109/ICAISET66439.2026.11541308",
        "same_as": [
            "https://doi.org/10.1109/ICAISET66439.2026.11541308",
            "https://ieeexplore.ieee.org/document/11541308",
        ],
        "pdf": None,
        "keywords": [
            "agent identity",
            "service authentication",
            "request-scoped authorization",
            "enterprise AI security",
            "agent-to-service integration",
            "attestation",
        ],
        "abstract": "Secure agent-to-service context exchange requires strong guarantees that both the calling agent and the target service are authentic. Without such guarantees, systems remain vulnerable to impersonation, context interception, and privilege abuse. While prior work has primarily focused on prompt injection defenses, output filtering, and access control policies, the verification of entity authenticity at the moment of context exchange remains underexplored. Moreover, existing transport-layer mechanisms such as mutual TLS do not sufficiently bind application-layer requests to verified agent and service identities. In this paper, we introduce the Trust-Bounded Identity Verification Layer (TBIVL), a unified application-layer framework that enforces identity verification and request-scoped authorization prior to context exchange. TBIVL integrates agent attestation, service authenticity validation, and fine-grained authorization into a single decision layer, ensuring that only trusted interactions are permitted. We implement a prototype and evaluate it through both controlled experiments and large-scale simulations. In a controlled setting (five scenarios, 1,000 requests) and a broader simulation (100 agents, 50 services, including 10 spoofed entities, across 10,000 requests), TBIVL successfully rejected all malicious requests. Additional sensitivity analysis across varying malicious traffic ratios (5–50%) showed consistent resilience with no successful attacks observed. The system maintained a mean latency overhead of less than 0.04 ms per request. These results demonstrate that combining agent attestation, service validation, and scoped authorization at the application layer can effectively mitigate impersonation and spoofing attacks while introducing minimal performance overhead.",
        "problem": "Agent-to-service context exchange remains vulnerable to impersonation and privilege abuse when authenticity is not verified at the application layer, and mutual TLS alone does not bind requests to verified agent/service identities.",
        "contributions": [
            "TBIVL application-layer framework combining agent attestation, service authenticity validation, and request-scoped authorization.",
            "Prototype evaluation in controlled and large-scale spoofing simulations.",
            "Sensitivity analysis across malicious traffic ratios with measured latency overhead.",
        ],
        "methodology": "Controlled experiments (five scenarios, 1,000 requests) and a broader simulation with 100 agents, 50 services including 10 spoofed entities, across 10,000 requests, plus sensitivity analysis over 5–50% malicious traffic.",
        "findings": "In the reported experiments, TBIVL rejected all malicious requests across evaluated settings and maintained mean latency overhead below 0.04 ms per request.",
        "related_research": "Complements prompt-injection defenses and policy engines by focusing on entity authenticity and request-scoped authorization at the moment of context exchange.",
        "scope": "Prototype and simulation evaluation of application-layer identity verification for agent-to-service calls.",
        "limitations": "Results depend on the simulated adversarial model and attestation assumptions. Broader deployment still requires integration with enterprise identity providers, key management, and audit systems.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/ICAISET66439.2026.11541308"},
        ],
        "related_pubs": [
            "policy-compliant-multi-agent-orchestration",
            "event-correlated-mcp-agents",
            "cloudnative-database-security",
        ],
        "related_articles": [],
        "topics": [
            "trustworthy-ai-agent-identity-governance",
            "asynchronous-ai-agents-mcp",
        ],
        "ieee_cite": 'S. R. K. V. Bayyavarapu, S. Songa, and S. P. Nandi, "TBIVL: A Unified Identity Verification Layer for Secure Agent-to-Service Context Exchange," in Proc. 2026 Int. Conf. Artificial Intelligence, Systems, and Emerging Technologies (ICAISET), 2026, pp. 1-7, doi: 10.1109/ICAISET66439.2026.11541308.',
        "apa_cite": "Bayyavarapu, S. R. K. V., Songa, S., & Nandi, S. P. (2026). TBIVL: A unified identity verification layer for secure agent-to-service context exchange. In 2026 International Conference on Artificial Intelligence, Systems, and Emerging Technologies (ICAISET) (pp. 1-7). IEEE. https://doi.org/10.1109/ICAISET66439.2026.11541308",
        "bibtex_key": "bayyavarapu2026tbivl",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Bayyavarapu, Siva Rama Krishna Varma and Songa, Srinivasateja and Nandi, Siva Prasad",
            "title": "{TBIVL}: A Unified Identity Verification Layer for Secure Agent-to-Service Context Exchange",
            "booktitle": "2026 International Conference on Artificial Intelligence, Systems, and Emerging Technologies (ICAISET)",
            "year": "2026",
            "pages": "1--7",
            "publisher": "IEEE",
            "doi": "10.1109/ICAISET66439.2026.11541308",
            "url": "https://doi.org/10.1109/ICAISET66439.2026.11541308",
        },
        "description": "TBIVL is an application-layer framework for agent attestation, service authenticity validation, and request-scoped authorization in enterprise AI systems.",
    },
    {
        "slug": "policy-compliant-multi-agent-orchestration",
        "status": "Published",
        "record_label": "IEEE published",
        "status_note": "IEEE ICAISET 2026",
        "findings_heading": "Key Insights and Practical Implications",
        "title": "Safe and Policy-Compliant Multi-Agent Orchestration for Enterprise AI",
        "short_title": "Policy-Compliant Multi-Agent Orchestration",
        "authors": [
            "Vinil Pasupuleti",
            "Shyalendar Reddy Allala",
            "Siva Rama Krishna Varma Bayyavarapu",
            "Shrey Tyagi",
        ],
        "venue_type": "conference",
        "venue": "2026 International Conference on Artificial Intelligence, Systems, and Emerging Technologies (ICAISET)",
        "venue_short": "IEEE ICAISET 2026",
        "date": "2026-04-21",
        "date_iso": "2026-04-21",
        "pages": "1-5",
        "doi": "10.1109/ICAISET66439.2026.11541969",
        "same_as": [
            "https://doi.org/10.1109/ICAISET66439.2026.11541969",
            "https://ieeexplore.ieee.org/document/11541969",
        ],
        "pdf": None,
        "keywords": [
            "multi-agent orchestration",
            "policy compliance",
            "AI governance",
            "constraint-aware systems",
            "enterprise AI",
            "runtime middleware",
        ],
        "abstract": "Enterprise AI systems increasingly deploy multiple intelligent agents across mission-critical workflows that must satisfy hard policy constraints, bounded risk exposure, and comprehensive auditability requirements such as SOX, HIPAA, and GDPR. Existing coordination methods—including cooperative multi-agent reinforcement learning, consensus protocols, and centralized planners—optimize expected reward while treating constraints implicitly. This paper introduces CAMCO (Constraint-Aware Multi-Agent Cognitive Orchestration), a runtime coordination layer that models multi-agent decision-making as a constrained optimization problem. CAMCO integrates three mechanisms: a constraint projection engine enforcing policy-feasible actions through convex projection, adaptive risk-weighted Lagrangian utility shaping, and an iterative negotiation protocol with bounded convergence. Unlike training-time constrained reinforcement learning, CAMCO operates as deployment-time middleware compatible with any agent architecture, with policy predicates designed for integration with production engines such as OPA. Evaluation across three enterprise scenarios, including comparison with a constrained Lagrangian baseline, demonstrates zero policy violations, risk exposure below threshold, 92–97% utility retention, and mean convergence in 2.4 iterations.",
        "problem": "Enterprise multi-agent systems must obey hard policy, risk, and audit constraints, but many coordination methods optimize reward while treating constraints only implicitly.",
        "contributions": [
            "CAMCO runtime coordination layer for constraint-aware multi-agent decision-making.",
            "Constraint projection, risk-weighted Lagrangian utility shaping, and bounded iterative negotiation.",
            "Deployment-time middleware design intended to work with policy engines such as OPA.",
        ],
        "methodology": "Evaluation across three enterprise scenarios, including comparison against a constrained Lagrangian baseline, measuring policy violations, risk exposure, utility retention, and negotiation convergence.",
        "findings": "Reported results include zero policy violations in the evaluated scenarios, risk exposure below threshold, 92–97% utility retention, and mean convergence in 2.4 iterations.",
        "related_research": "Related to constrained multi-agent reinforcement learning and enterprise AI governance, but focuses on deployment-time orchestration rather than training-time constraint learning alone.",
        "scope": "Runtime middleware evaluation on three enterprise scenarios rather than a broad multi-industry field deployment study.",
        "limitations": "Policy predicates, risk thresholds, and scenario design shape the reported outcomes. Integration quality still depends on accurate policy encoding and observability of agent actions.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/ICAISET66439.2026.11541969"},
        ],
        "related_pubs": [
            "tbivl-identity-verification",
            "event-correlated-mcp-agents",
            "aintma-agentic-test-management",
        ],
        "related_articles": [],
        "topics": [
            "trustworthy-ai-agent-identity-governance",
            "asynchronous-ai-agents-mcp",
        ],
        "ieee_cite": 'V. Pasupuleti, S. R. Allala, S. R. K. V. Bayyavarapu, and S. Tyagi, "Safe and Policy-Compliant Multi-Agent Orchestration for Enterprise AI," in Proc. 2026 Int. Conf. Artificial Intelligence, Systems, and Emerging Technologies (ICAISET), 2026, pp. 1-5, doi: 10.1109/ICAISET66439.2026.11541969.',
        "apa_cite": "Pasupuleti, V., Allala, S. R., Bayyavarapu, S. R. K. V., & Tyagi, S. (2026). Safe and policy-compliant multi-agent orchestration for enterprise AI. In 2026 International Conference on Artificial Intelligence, Systems, and Emerging Technologies (ICAISET) (pp. 1-5). IEEE. https://doi.org/10.1109/ICAISET66439.2026.11541969",
        "bibtex_key": "pasupuleti2026camco",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Pasupuleti, Vinil and Allala, Shyalendar Reddy and Bayyavarapu, Siva Rama Krishna Varma and Tyagi, Shrey",
            "title": "Safe and Policy-Compliant Multi-Agent Orchestration for Enterprise {AI}",
            "booktitle": "2026 International Conference on Artificial Intelligence, Systems, and Emerging Technologies (ICAISET)",
            "year": "2026",
            "pages": "1--5",
            "publisher": "IEEE",
            "doi": "10.1109/ICAISET66439.2026.11541969",
            "url": "https://doi.org/10.1109/ICAISET66439.2026.11541969",
        },
        "description": "Constraint-aware runtime orchestration for policy-compliant, auditable multi-agent enterprise AI systems.",
    },
    {
        "slug": "feature-platform-reliability",
        "status": "Published",
        "record_label": "IEEE published",
        "status_note": "IEEE ICAISET 2026",
        "findings_heading": "Key Insights and Practical Implications",
        "title": "Feature Platforms as Reliability Systems: A Taxonomy, Control Matrix, and SLI/SLO Playbook",
        "short_title": "Feature Platforms as Reliability Systems",
        "authors": [
            "Vinay Soni",
            "Neha Agrawal",
            "Siva Rama Krishna Varma Bayyavarapu",
            "Gajendra Babu Thokala",
            "Sandeep Shivam",
        ],
        "venue_type": "conference",
        "venue": "2026 International Conference on Artificial Intelligence, Systems, and Emerging Technologies (ICAISET)",
        "venue_short": "IEEE ICAISET 2026",
        "date": "2026-04-21",
        "date_iso": "2026-04-21",
        "pages": "1-6",
        "doi": "10.1109/ICAISET66439.2026.11541404",
        "same_as": [
            "https://doi.org/10.1109/ICAISET66439.2026.11541404",
            "https://ieeexplore.ieee.org/document/11541404",
        ],
        "pdf": None,
        "keywords": [
            "feature platforms",
            "machine learning reliability",
            "SLI",
            "SLO",
            "freshness",
            "feature correctness",
        ],
        "abstract": "Feature platforms fail in ways that standard service monitoring does not capture. A platform can be available while models degrade because of stale values, online-offline mismatch, join drops, or semantic drift. This paper treats the feature platform as a reliability system with explicit objectives for correctness, freshness, and availability. We contribute a compact failure taxonomy, a set of reliability gates that turn contracts and measurements into release decisions, and a starter SLI/SLO playbook with an error-budget policy. We also report empirical results from a local benchmark that injects common faults in a Feast and Redis stack and measures detection latency and sampling overhead.",
        "problem": "Feature platforms can remain available while model quality degrades due to stale values, online/offline mismatch, join drops, or semantic drift that ordinary service monitoring misses.",
        "contributions": [
            "Failure taxonomy for feature platforms.",
            "Reliability gates that convert contracts and measurements into release decisions.",
            "Starter SLI/SLO playbook with error-budget policy, plus a Feast/Redis fault-injection benchmark.",
        ],
        "methodology": "Local benchmark injecting common faults into a Feast and Redis stack and measuring detection latency and sampling overhead.",
        "findings": "The paper reports empirical detection latency and sampling overhead results from the local fault-injection benchmark; the primary contribution is the reliability taxonomy, control matrix, and SLI/SLO playbook rather than a single headline accuracy metric.",
        "related_research": "Extends SRE-style reliability thinking to ML feature platforms, where correctness and freshness failures differ from conventional service outages.",
        "scope": "Local Feast/Redis benchmark and practice framework for feature-platform reliability.",
        "limitations": "Benchmark results are environment-specific. Organizations still need to calibrate SLIs and gates to their feature contracts, data freshness requirements, and model risk tolerance.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/ICAISET66439.2026.11541404"},
        ],
        "related_pubs": [
            "service-health-engineering",
            "llmdebug-microservices-root-cause-analysis",
            "self-supervised-software-defects",
        ],
        "related_articles": [],
        "topics": [
            "distributed-systems-reliability-aiops",
        ],
        "ieee_cite": 'V. Soni, N. Agrawal, S. R. K. V. Bayyavarapu, G. B. Thokala, and S. Shivam, "Feature Platforms as Reliability Systems: A Taxonomy, Control Matrix, and SLI/SLO Playbook," in Proc. 2026 Int. Conf. Artificial Intelligence, Systems, and Emerging Technologies (ICAISET), 2026, pp. 1-6, doi: 10.1109/ICAISET66439.2026.11541404.',
        "apa_cite": "Soni, V., Agrawal, N., Bayyavarapu, S. R. K. V., Thokala, G. B., & Shivam, S. (2026). Feature platforms as reliability systems: A taxonomy, control matrix, and SLI/SLO playbook. In 2026 International Conference on Artificial Intelligence, Systems, and Emerging Technologies (ICAISET) (pp. 1-6). IEEE. https://doi.org/10.1109/ICAISET66439.2026.11541404",
        "bibtex_key": "soni2026featureplatforms",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Soni, Vinay and Agrawal, Neha and Bayyavarapu, Siva Rama Krishna Varma and Thokala, Gajendra Babu and Shivam, Sandeep",
            "title": "Feature Platforms as Reliability Systems: A Taxonomy, Control Matrix, and {SLI}/{SLO} Playbook",
            "booktitle": "2026 International Conference on Artificial Intelligence, Systems, and Emerging Technologies (ICAISET)",
            "year": "2026",
            "pages": "1--6",
            "publisher": "IEEE",
            "doi": "10.1109/ICAISET66439.2026.11541404",
            "url": "https://doi.org/10.1109/ICAISET66439.2026.11541404",
        },
        "description": "A reliability taxonomy, control matrix, and SLI/SLO playbook for feature correctness, freshness, and availability.",
    },
    {
        "slug": "llmdebug-microservices-root-cause-analysis",
        "status": "Published",
        "status_note": "IEEE AAIML 2026",
        "title": "LLMDebug: Prompt-Engineered Large Language Models for Automated Root Cause Analysis in Microservices Architectures",
        "short_title": "LLMDebug for Microservices Root Cause Analysis",
        "authors": [
            "Tejas Pravinbhai Patel",
            "Siva Rama Krishna Varma Bayyavarapu",
            "Vinay Soni",
            "Rajesh Purushothaman",
            "Gajendra Babu Thokala",
            "Viswanathan Ranganathan",
        ],
        "venue_type": "conference",
        "venue": "2026 International Conference on Advances in Artificial Intelligence and Machine Learning (AAIML)",
        "venue_short": "IEEE AAIML 2026",
        "date": "2026-03-20",
        "date_iso": "2026-03-20",
        "pages": "373-380",
        "doi": "10.1109/AAIML67890.2026.11498111",
        "same_as": [
            "https://doi.org/10.1109/AAIML67890.2026.11498111",
            "https://ieeexplore.ieee.org/document/11498111",
        ],
        "pdf": None,
        "keywords": [
            "microservices",
            "root cause analysis",
            "large language models",
            "retrieval-augmented generation",
            "AIOps",
            "prompt engineering",
        ],
        "abstract": "Debugging failures in modern microservices architectures presents significant challenges due to distributed execution, complex inter-service dependencies, and massive log volumes. Traditional rule-based approaches struggle with novel failure patterns and require extensive manual expertise. This paper introduces LLMDebug, a framework leveraging prompt-engineered Large Language Models (LLMs) for automated root cause analysis in distributed systems. We propose a multi-stage prompting strategy that combines chain-of-thought reasoning, retrieval-augmented generation (RAG), and multi-agent collaboration to diagnose failures across microservices. The framework achieves 89.3% accuracy (95% CI: 87.9–90.7%) in identifying root causes across 12 common failure scenarios, reducing mean time to resolution (MTTR) by 68% compared with traditional monitoring tools. Evaluation on a microservices testbed with eight services demonstrates that LLMDebug outperforms baselines including DeepLog, LogRobust, and MicroRCA by 12.9–31 percentage points. Ablation studies examine the contribution of each prompting strategy, and the implementation, datasets, and evaluation framework support reproducibility.",
        "problem": "Microservices failures are hard to diagnose because of distributed execution, dependency complexity, and high log volume; rule-based methods struggle with novel failure patterns.",
        "contributions": [
            "LLMDebug multi-stage prompting framework combining chain-of-thought, RAG, and multi-agent collaboration.",
            "Evaluation across 12 common failure scenarios on an eight-service testbed.",
            "Ablation analysis of prompting strategy contributions and a reproducibility-oriented implementation/dataset release statement.",
        ],
        "methodology": "Prompt-engineered LLM diagnosis evaluated on a realistic microservices testbed with eight services and 12 common failure scenarios, including baseline comparisons and ablations.",
        "findings": "Reported accuracy is 89.3% (95% CI 87.9–90.7%) with a 68% MTTR reduction versus traditional monitoring tools, and 12.9–31 percentage-point gains over DeepLog, LogRobust, and MicroRCA under the paper's evaluation.",
        "related_research": "Builds on log-based anomaly detection and microservices RCA systems while shifting diagnosis toward prompt-engineered LLM agents with retrieval support.",
        "scope": "Testbed evaluation over defined failure scenarios rather than open-world production incident corpora across many organizations.",
        "limitations": "Accuracy depends on the evaluated failure set, retrieval corpus quality, and model prompting. Public code/dataset links were not attached to the site record at audit time even though the paper states a reproducibility release intent.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/AAIML67890.2026.11498111"},
        ],
        "related_pubs": [
            "sla-aware-incident-routing",
            "service-health-engineering",
            "self-supervised-software-defects",
            "feature-platform-reliability",
        ],
        "related_articles": [
            {"label": "From Alerts to Autonomy: Event-Correlated Agent Frameworks", "href": "../blog/event-correlated-agent-framework.html"},
        ],
        "topics": [
            "distributed-systems-reliability-aiops",
            "asynchronous-ai-agents-mcp",
        ],
        "ieee_cite": 'T. P. Patel, S. R. K. V. Bayyavarapu, V. Soni, R. Purushothaman, G. B. Thokala, and V. Ranganathan, "LLMDebug: Prompt-Engineered Large Language Models for Automated Root Cause Analysis in Microservices Architectures," in Proc. 2026 Int. Conf. Advances in Artificial Intelligence and Machine Learning (AAIML), 2026, pp. 373-380, doi: 10.1109/AAIML67890.2026.11498111.',
        "apa_cite": "Patel, T. P., Bayyavarapu, S. R. K. V., Soni, V., Purushothaman, R., Thokala, G. B., & Ranganathan, V. (2026). LLMDebug: Prompt-engineered large language models for automated root cause analysis in microservices architectures. In 2026 International Conference on Advances in Artificial Intelligence and Machine Learning (AAIML) (pp. 373-380). IEEE. https://doi.org/10.1109/AAIML67890.2026.11498111",
        "bibtex_key": "patel2026llmdebug",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Patel, Tejas Pravinbhai and Bayyavarapu, Siva Rama Krishna Varma and Soni, Vinay and Purushothaman, Rajesh and Thokala, Gajendra Babu and Ranganathan, Viswanathan",
            "title": "{LLMDebug}: Prompt-Engineered Large Language Models for Automated Root Cause Analysis in Microservices Architectures",
            "booktitle": "2026 International Conference on Advances in Artificial Intelligence and Machine Learning (AAIML)",
            "year": "2026",
            "pages": "373--380",
            "publisher": "IEEE",
            "doi": "10.1109/AAIML67890.2026.11498111",
            "url": "https://doi.org/10.1109/AAIML67890.2026.11498111",
        },
        "description": "LLMDebug applies prompt-engineered language models, retrieval, and multi-agent analysis to root-cause diagnosis in distributed microservices.",
    },
    {
        "slug": "cloudnative-database-security",
        "status": "Published",
        "record_label": "IEEE published",
        "status_note": "IEEE SoutheastCon 2026",
        "findings_heading": "Key Insights and Practical Implications",
        "title": "Multi-Layered Security Architecture for Cloudnative Databases- Design Patterns and Implementation",
        "short_title": "Cloud-Native Database Security Architecture",
        "authors": [
            "Chaitanya Kulkarni",
            "Chandrashekhar Medicherla",
            "Bharadwaj Vulugundam",
            "Tejas Pravinbhai Patel",
            "Milan Parikh",
            "Siva Rama Krishna Varma Bayyavarapu",
        ],
        "venue_type": "conference",
        "venue": "SoutheastCon 2026",
        "venue_short": "IEEE SoutheastCon 2026",
        "date": "2026-02-20",
        "date_iso": "2026-02-20",
        "pages": "1-6",
        "doi": "10.1109/SoutheastCon63549.2026.11476097",
        "same_as": [
            "https://doi.org/10.1109/SoutheastCon63549.2026.11476097",
            "https://ieeexplore.ieee.org/document/11476097",
        ],
        "pdf": None,
        "keywords": [
            "cloud-native databases",
            "defense in depth",
            "identity and access management",
            "data protection",
            "resilience",
            "database security",
        ],
        "abstract": "Cloud-native databases operate in shared, elastic infrastructure environments that introduce distinct security challenges compared with traditional on-premises deployments. Industry data indicates that 83% of organizations experienced cloud security incidents in 2024, with misconfigurations and access control weaknesses identified as primary threat vectors. This paper presents a comprehensive multi-layered security architecture comprising five defense layers: network isolation, identity and access management, data protection, monitoring and audit, and resilience and recovery. We introduce platform-agnostic design patterns for each layer and validate the framework through implementation analysis on Oracle Autonomous Database Serverless managing more than 50,000 production databases. Performance analysis demonstrates that properly architected security layers impose an average 8–10% overhead while providing defense-in-depth protection. The framework contributes generalizable security patterns, quantitative performance metrics, and operational practices validated through production deployments maintaining 99.99% availability. The findings indicate that cloud-native databases can meet stringent security requirements without sacrificing performance when security is architecturally integrated from the outset.",
        "problem": "Cloud-native databases face misconfiguration and access-control risks that differ from traditional on-premises deployments and require layered controls without unacceptable performance cost.",
        "contributions": [
            "Five-layer defense-in-depth architecture for cloud-native databases.",
            "Platform-agnostic design patterns spanning network, identity, data protection, monitoring, and recovery.",
            "Implementation analysis on a large Oracle Autonomous Database Serverless estate with overhead and availability reporting.",
        ],
        "methodology": "Implementation analysis on Oracle Autonomous Database Serverless managing more than 50,000 production databases, with performance overhead and availability measurements.",
        "findings": "Reported average security-layer overhead of 8–10% with production deployments maintaining 99.99% availability under the paper's analysis.",
        "related_research": "Connects cloud security architecture, database hardening, and operational resilience patterns for elastic shared infrastructure.",
        "scope": "Architecture and production-implementation analysis focused on cloud-native database platforms, with primary validation on Oracle Autonomous Database Serverless.",
        "limitations": "Quantitative results are tied to the studied platform and operational context. Pattern transfer to other engines still requires local threat modeling and control mapping.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/SoutheastCon63549.2026.11476097"},
        ],
        "related_pubs": [
            "tbivl-identity-verification",
            "adaptive-llm-inference-routing",
            "sla-aware-scheduling",
        ],
        "related_articles": [
            {"label": "Enterprise SaaS Integrations", "href": "../blog/enterprise-saas-integrations.html"},
        ],
        "topics": [
            "multi-tenant-cloud-orchestration",
            "trustworthy-ai-agent-identity-governance",
        ],
        "ieee_cite": 'C. Kulkarni, C. Medicherla, B. Vulugundam, T. P. Patel, M. Parikh, and S. R. K. V. Bayyavarapu, "Multi-Layered Security Architecture for Cloudnative Databases- Design Patterns and Implementation," in Proc. SoutheastCon 2026, 2026, pp. 1-6, doi: 10.1109/SoutheastCon63549.2026.11476097.',
        "apa_cite": "Kulkarni, C., Medicherla, C., Vulugundam, B., Patel, T. P., Parikh, M., & Bayyavarapu, S. R. K. V. (2026). Multi-layered security architecture for cloudnative databases- design patterns and implementation. In SoutheastCon 2026 (pp. 1-6). IEEE. https://doi.org/10.1109/SoutheastCon63549.2026.11476097",
        "bibtex_key": "kulkarni2026cloudnativedb",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Kulkarni, Chaitanya and Medicherla, Chandrashekhar and Vulugundam, Bharadwaj and Patel, Tejas Pravinbhai and Parikh, Milan and Bayyavarapu, Siva Rama Krishna Varma",
            "title": "Multi-Layered Security Architecture for Cloudnative Databases- Design Patterns and Implementation",
            "booktitle": "SoutheastCon 2026",
            "year": "2026",
            "pages": "1--6",
            "publisher": "IEEE",
            "doi": "10.1109/SoutheastCon63549.2026.11476097",
            "url": "https://doi.org/10.1109/SoutheastCon63549.2026.11476097",
        },
        "description": "Defense-in-depth design patterns for network isolation, identity, data protection, monitoring, and recovery in cloud-native databases.",
    },
    {
        "slug": "self-supervised-software-defects",
        "status": "Published",
        "status_note": "IEEE QPAIN 2026",
        "title": "Self-Supervised Learning Framework for Identifying Unseen Software Defects",
        "short_title": "Self-Supervised Detection of Unseen Software Defects",
        "authors": [
            "Vinil Pasupuleti",
            "Siva Rama Krishna Varma Bayyavarapu",
        ],
        "venue_type": "conference",
        "venue": "2026 IEEE 2nd International Conference on Quantum Photonics, Artificial Intelligence & Networking (QPAIN)",
        "venue_short": "IEEE QPAIN 2026",
        "date": "2026-04-16",
        "date_iso": "2026-04-16",
        "pages": None,
        "doi": "10.1109/QPAIN69676.2026.11546597",
        "same_as": [
            "https://doi.org/10.1109/QPAIN69676.2026.11546597",
            "https://ieeexplore.ieee.org/document/11546597",
        ],
        "pdf": None,
        "keywords": [
            "software defects",
            "self-supervised learning",
            "contrastive learning",
            "CodeBERT",
            "anomaly detection",
            "software reliability",
        ],
        "abstract": "This research presents a self-supervised approach for automatically identifying new and previously unobserved software defects without labeled defect data. Contrastive self-supervised learning enables the model to learn useful representations by distinguishing normal and anomalous patterns across software artifacts. Source code, execution logs, and test results are combined to capture syntactic, semantic, and behavioral properties of software systems. The framework uses a transformer-based CodeBERT encoder and contrastive objectives to learn defect-sensitive representations from unlabeled data. By modeling relationships among software artifacts, the approach can generalize to bugs and zero-day defects that were not observed during training. Experimental analysis indicates that the framework can detect hidden and new defects with limited human intervention, reducing labeling costs and improving scalability for continuously evolving software development environments.",
        "problem": "Labeled defect datasets are costly and incomplete, limiting supervised detectors when previously unseen or zero-day defects appear.",
        "contributions": [
            "Contrastive self-supervised framework for unseen defect identification without labeled defect data.",
            "Multi-artifact representation using source code, execution logs, and test results.",
            "CodeBERT-based encoding with contrastive objectives aimed at defect-sensitive representations.",
        ],
        "methodology": "Transformer-based CodeBERT encoding with contrastive self-supervised learning over code, logs, and test artifacts, followed by experimental analysis of detection of hidden/new defects.",
        "findings": "The paper reports that the framework can detect hidden and new defects with limited human intervention and reduced labeling cost; detailed numeric tables should be taken from the official IEEE record.",
        "related_research": "Related to self-supervised anomaly detection and learning-based software defect prediction, with emphasis on unlabeled multi-artifact representations.",
        "scope": "Learning framework and experimental analysis for unseen software defect identification.",
        "limitations": "Generalization depends on artifact coverage and the distribution shift between training systems and novel defects. Author naming on some indexes uses shortened forms; this page uses the full scholarly name.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/QPAIN69676.2026.11546597"},
        ],
        "related_pubs": [
            "llmdebug-microservices-root-cause-analysis",
            "feature-platform-reliability",
            "aintma-agentic-test-management",
        ],
        "related_articles": [],
        "topics": [
            "distributed-systems-reliability-aiops",
        ],
        "ieee_cite": 'V. Pasupuleti and S. R. K. V. Bayyavarapu, "Self-Supervised Learning Framework for Identifying Unseen Software Defects," in Proc. 2026 IEEE 2nd Int. Conf. Quantum Photonics, Artificial Intelligence & Networking (QPAIN), 2026, doi: 10.1109/QPAIN69676.2026.11546597.',
        "apa_cite": "Pasupuleti, V., & Bayyavarapu, S. R. K. V. (2026). Self-supervised learning framework for identifying unseen software defects. In 2026 IEEE 2nd International Conference on Quantum Photonics, Artificial Intelligence & Networking (QPAIN). IEEE. https://doi.org/10.1109/QPAIN69676.2026.11546597",
        "bibtex_key": "pasupuleti2026selfsupervised",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Pasupuleti, Vinil and Bayyavarapu, Siva Rama Krishna Varma",
            "title": "Self-Supervised Learning Framework for Identifying Unseen Software Defects",
            "booktitle": "2026 IEEE 2nd International Conference on Quantum Photonics, Artificial Intelligence \\& Networking (QPAIN)",
            "year": "2026",
            "publisher": "IEEE",
            "doi": "10.1109/QPAIN69676.2026.11546597",
            "url": "https://doi.org/10.1109/QPAIN69676.2026.11546597",
        },
        "description": "A self-supervised learning framework that combines source code, execution logs, and test results to identify unseen software defects.",
    },
    {
        "slug": "sla-aware-scheduling",
        "status": "Published",
        "status_note": "IEEE AIC 2026; Best Paper Award track recognition",
        "title": "SLA-Aware Scheduling with Slack-Weighted Prioritization for Multi-Tenant Cloud Orchestration Systems",
        "short_title": "SLA-Aware Slack-Weighted Scheduling",
        "authors": [
            "Siva Rama Krishna Varma Bayyavarapu",
            "Srinivasateja Songa",
            "Shyalendar Reddy Allala",
            "Tejas Pravinbhai Patel",
            "Shrey Tyagi",
        ],
        "venue_type": "conference",
        "venue": "2026 IEEE 5th World Conference on Applied Intelligence and Computing (AIC)",
        "venue_short": "IEEE AIC 2026",
        "date": "2026-08",
        "date_iso": "2026-08",
        "pages": "176-180",
        "doi": "10.1109/aic70896.2026.11717059",
        "same_as": [
            "https://doi.org/10.1109/aic70896.2026.11717059",
            "https://ieeexplore.ieee.org/document/11717059",
        ],
        "pdf": None,
        "keywords": [
            "multi-tenant scheduling",
            "SLA compliance",
            "cloud orchestration",
            "slack-weighted prioritization",
            "fairness",
            "SaaS platforms",
        ],
        "abstract": "Multi-tenant Software-as-a-Service (SaaS) platforms must satisfy heterogeneous Service Level Agreements (SLAs) while balancing tenant priorities under dynamic load. Existing schedulers such as Earliest Deadline First (EDF) emphasize deadline urgency, while proportional-share mechanisms such as Two-Dimensional Fair Queueing (2DFQ) emphasize allocation fairness; however, neither directly targets SLA compliance and cross-tenant latency disparity within a single interpretable rule. We present SLA-FairSched, a scheduling policy that assigns dynamic priority using a weight-to-slack score, where slack denotes remaining time before a job violates its tenant deadline. The score increases as slack shrinks and remains weight-sensitive when deadlines are not imminent, so SLA compliance and response-time disparity can be balanced in one rule. We evaluate SLA-FairSched using discrete-event simulation with 100 tenants, a 10:1 weight ratio, and 30 runs across system loads up to ρ = 0.95. At high load, SLA-FairSched reduces the tenant-weighted mean SLA violation rate by 18–29% compared to EDF and the HAVEN-style proxy. Although 2DFQ achieves a lower raw violation rate at extreme load, SLA-FairSched improves Jain’s response-time equality from 0.38 to 0.85 at ρ = 0.95, showing lower violation rates need not coincide with equal cross-tenant latency. Slack-weighted prioritization therefore improves SLA outcomes while holding down cross-tenant response-time disparity in multi-tenant cloud orchestration.",
        "problem": "Multi-tenant SaaS schedulers often optimize either deadline urgency or proportional fairness, but struggle to jointly manage SLA compliance and cross-tenant latency disparity under one interpretable rule.",
        "contributions": [
            "SLA-FairSched priority rule based on a weight-to-slack score.",
            "Discrete-event simulation comparing EDF, HAVEN-style proxy, and 2DFQ under high load.",
            "Analysis linking SLA violation rate and Jain’s response-time equality.",
        ],
        "methodology": "Discrete-event simulation with 100 tenants, a 10:1 weight ratio, and 30 runs across system loads up to ρ = 0.95.",
        "findings": "At high load, SLA-FairSched reduces tenant-weighted mean SLA violation rate by 18–29% versus EDF and a HAVEN-style proxy, and improves Jain’s response-time equality from 0.38 to 0.85 at ρ = 0.95, while 2DFQ can still show a lower raw violation rate at extreme load.",
        "related_research": "Related to classic real-time scheduling (EDF), proportional-share scheduling, and multi-tenant cloud orchestration fairness.",
        "scope": "Simulation study of scheduling policy behavior for multi-tenant orchestration workloads.",
        "limitations": "Results are simulation-based under stated load and weight assumptions. Production orchestration systems may introduce queueing, placement, and dependency effects not fully captured by the model.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/aic70896.2026.11717059"},
            {"label": "IEEE Xplore record", "href": "https://ieeexplore.ieee.org/document/11717059"},
        ],
        "related_pubs": [
            "sla-aware-incident-routing",
            "adaptive-llm-inference-routing",
            "cloudnative-database-security",
            "event-correlated-mcp-agents",
        ],
        "related_articles": [
            {"label": "Enterprise SaaS Integrations", "href": "../blog/enterprise-saas-integrations.html"},
        ],
        "topics": [
            "multi-tenant-cloud-orchestration",
            "distributed-systems-reliability-aiops",
        ],
        "ieee_cite": 'S. R. K. V. Bayyavarapu, S. Songa, S. R. Allala, T. P. Patel, and S. Tyagi, "SLA-Aware Scheduling with Slack-Weighted Prioritization for Multi-Tenant Cloud Orchestration Systems," in Proc. 2026 IEEE 5th World Conf. Applied Intelligence and Computing (AIC), 2026, pp. 176-180, doi: 10.1109/aic70896.2026.11717059.',
        "apa_cite": "Bayyavarapu, S. R. K. V., Songa, S., Allala, S. R., Patel, T. P., & Tyagi, S. (2026). SLA-aware scheduling with slack-weighted prioritization for multi-tenant cloud orchestration systems. In 2026 IEEE 5th World Conference on Applied Intelligence and Computing (AIC) (pp. 176-180). IEEE. https://doi.org/10.1109/aic70896.2026.11717059",
        "bibtex_key": "bayyavarapu2026slasched",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Bayyavarapu, Siva Rama Krishna Varma and Songa, Srinivasateja and Allala, Shyalendar Reddy and Patel, Tejas Pravinbhai and Tyagi, Shrey",
            "title": "{SLA}-Aware Scheduling with Slack-Weighted Prioritization for Multi-Tenant Cloud Orchestration Systems",
            "booktitle": "2026 IEEE 5th World Conference on Applied Intelligence and Computing (AIC)",
            "year": "2026",
            "pages": "176--180",
            "publisher": "IEEE",
            "doi": "10.1109/aic70896.2026.11717059",
            "url": "https://doi.org/10.1109/aic70896.2026.11717059",
        },
        "description": "Slack-weighted prioritization for multi-tenant cloud orchestration that balances SLA compliance and cross-tenant response-time fairness.",
    },
    {
        "slug": "adaptive-llm-inference-routing",
        "status": "Published",
        "status_note": "IEEE SoutheastCon 2026",
        "title": "Adaptive Load Balancing for Multi-Tier LLM Inference with Dynamic Model Routing",
        "short_title": "Adaptive Multi-Tier LLM Inference Routing",
        "authors": [
            "Tejas Pravinbhai Patel",
            "Chaitanya Kulkarni",
            "Sandeep Shivam",
            "Amit Kumar Padhy",
            "Viswanathan Ranganathan",
            "Siva Rama Krishna Varma Bayyavarapu",
        ],
        "venue_type": "conference",
        "venue": "SoutheastCon 2026",
        "venue_short": "IEEE SoutheastCon 2026",
        "date": "2026-02-20",
        "date_iso": "2026-02-20",
        "pages": "1-7",
        "doi": "10.1109/SoutheastCon63549.2026.11476301",
        "same_as": [
            "https://doi.org/10.1109/SoutheastCon63549.2026.11476301",
            "https://ieeexplore.ieee.org/document/11476301",
        ],
        "pdf": None,
        "keywords": [
            "LLM inference",
            "adaptive load balancing",
            "model routing",
            "SLO compliance",
            "multi-tier serving",
            "reinforcement learning",
        ],
        "abstract": "Large Language Model (LLM) inference systems face critical challenges in balancing latency, cost, and quality across heterogeneous GPU infrastructure. Existing approaches rely on static routing policies or simple load balancing, resulting in suboptimal resource utilization, high tail latencies, and excessive operational costs. This paper presents an adaptive load balancing framework for multi-tier LLM inference that dynamically routes requests based on real-time system state, request characteristics, and learned performance patterns. Our approach employs reinforcement learning to jointly optimize latency, cost, and Service Level Objective (SLO) compliance across edge, mid-tier, and cloud GPU resources. Experimental evaluation on a realistic workload of 5,000 requests demonstrates that our adaptive router reduces average latency by 51.18% and total operational cost by 70.08% compared to round-robin baseline, while achieving 12.02 percentage points fewer SLO violations. The system achieves these improvements through intelligent tier assignment that matches request complexity to appropriate model capacity.",
        "problem": "Static or naive load balancing for multi-tier LLM inference wastes capacity and hurts latency, cost, and SLO compliance across heterogeneous GPUs.",
        "contributions": [
            "Adaptive multi-tier LLM inference router using reinforcement learning.",
            "Joint optimization of latency, cost, and SLO compliance across edge, mid-tier, and cloud resources.",
            "Evaluation on a 5,000-request workload against round-robin routing.",
        ],
        "methodology": "Reinforcement-learning router evaluated on a realistic 5,000-request workload across heterogeneous GPU tiers.",
        "findings": "Reported reductions of 51.18% average latency and 70.08% operational cost versus round-robin, with 12.02 percentage points fewer SLO violations.",
        "related_research": "Related to LLM serving systems, speculative/adaptive decoding, and SLO-aware request routing across heterogeneous accelerators.",
        "scope": "Controlled workload evaluation of adaptive routing across multi-tier GPU resources.",
        "limitations": "Gains are relative to the studied workload and round-robin baseline. Production transfer depends on request mix, model tiers, and cost models.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/SoutheastCon63549.2026.11476301"},
        ],
        "related_pubs": [
            "distributed-adaptive-speculative-decoding",
            "sla-aware-scheduling",
            "llmdebug-microservices-root-cause-analysis",
        ],
        "related_articles": [],
        "topics": [
            "efficient-llm-inference-distributed-ai",
        ],
        "ieee_cite": 'T. P. Patel, C. Kulkarni, S. Shivam, A. K. Padhy, V. Ranganathan, and S. R. K. V. Bayyavarapu, "Adaptive Load Balancing for Multi-Tier LLM Inference with Dynamic Model Routing," in Proc. SoutheastCon 2026, 2026, pp. 1-7, doi: 10.1109/SoutheastCon63549.2026.11476301.',
        "apa_cite": "Patel, T. P., Kulkarni, C., Shivam, S., Padhy, A. K., Ranganathan, V., & Bayyavarapu, S. R. K. V. (2026). Adaptive load balancing for multi-tier LLM inference with dynamic model routing. In SoutheastCon 2026 (pp. 1-7). IEEE. https://doi.org/10.1109/SoutheastCon63549.2026.11476301",
        "bibtex_key": "patel2026adaptivellm",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Patel, Tejas Pravinbhai and Kulkarni, Chaitanya and Shivam, Sandeep and Padhy, Amit Kumar and Ranganathan, Viswanathan and Bayyavarapu, Siva Rama Krishna Varma",
            "title": "Adaptive Load Balancing for Multi-Tier {LLM} Inference with Dynamic Model Routing",
            "booktitle": "SoutheastCon 2026",
            "year": "2026",
            "pages": "1--7",
            "publisher": "IEEE",
            "doi": "10.1109/SoutheastCon63549.2026.11476301",
            "url": "https://doi.org/10.1109/SoutheastCon63549.2026.11476301",
        },
        "description": "Reinforcement-learning based adaptive routing for multi-tier LLM inference across heterogeneous GPU resources.",
    },
    {
        "slug": "distributed-adaptive-speculative-decoding",
        "status": "Published",
        "status_note": "IEEE ISDFS 2026",
        "title": "Distributed Adaptive Speculative Decoding: Accelerating Large Language Model Inference With Context-Aware Draft Selection",
        "short_title": "Distributed Adaptive Speculative Decoding",
        "authors": [
            "Tejas Pravinbhai Patel",
            "Vinay R Soni",
            "Amit Kumar Padhy",
            "Siva Rama Krishna Varma Bayyavarapu",
            "Milan Parikh",
        ],
        "venue_type": "conference",
        "venue": "2026 14th International Symposium on Digital Forensics and Security (ISDFS)",
        "venue_short": "IEEE ISDFS 2026",
        "date": "2026-03-19",
        "date_iso": "2026-03-19",
        "pages": "1-6",
        "doi": "10.1109/isdfs69419.2026.11459120",
        "same_as": [
            "https://doi.org/10.1109/isdfs69419.2026.11459120",
            "https://ieeexplore.ieee.org/document/11459120",
        ],
        "pdf": None,
        "keywords": [
            "speculative decoding",
            "LLM inference",
            "distributed serving",
            "draft model selection",
            "latency reduction",
            "fault-tolerant serving",
        ],
        "abstract": "Large Language Models (LLMs) have revolutionized natural language processing, yet their autoregressive generation process remains a critical bottleneck for real-time applications. Speculative decoding has emerged as a promising approach to accelerate inference by leveraging smaller draft models to predict future tokens, which are then verified in parallel by the target model. However, existing methods rely on fixed draft models and single-node execution, limiting their effectiveness across diverse input distributions and scalability in production environments. We propose Distributed Adaptive Speculative Decoding (DASD), a novel framework that introduces three key innovations: (1) context-aware draft model selection using a lightweight routing network that dynamically chooses optimal draft models based on input characteristics, (2) asynchronous distributed speculation that pipelines draft generation and target verification across multiple GPUs with fault-tolerant rollback mechanisms, and (3) adaptive speculation length that adjusts the number of speculative tokens based on real-time acceptance rates. Through extensive experiments on NVIDIA A4000 GPUs using Llama-3-8B and multiple draft models, we demonstrate that DASD achieves 2.6–2.8× speedup compared to standard autoregressive decoding and 15–20% improvement over fixed-strategy speculative decoding, while maintaining identical output quality. Our approach shows consistent gains across code generation (76% acceptance), factual QA (72% acceptance), and conversational tasks (68% acceptance). The proposed distributed protocol reduces end-to-end latency by 42% in multi-GPU settings and provides graceful degradation under GPU failures. We release our implementation and comprehensive benchmarks to facilitate future research in efficient LLM serving.",
        "problem": "Fixed-draft, single-node speculative decoding limits effectiveness across input distributions and multi-GPU production serving environments.",
        "contributions": [
            "Context-aware draft model selection via a lightweight routing network.",
            "Asynchronous distributed speculation with fault-tolerant rollback across GPUs.",
            "Adaptive speculation length driven by real-time acceptance rates.",
        ],
        "methodology": "Experiments on NVIDIA A4000 GPUs using Llama-3-8B with multiple draft models across code generation, factual QA, and conversational tasks.",
        "findings": "Reported 2.6–2.8× speedup versus autoregressive decoding, 15–20% improvement over fixed-strategy speculative decoding, task acceptance rates of 76%/72%/68%, and 42% end-to-end latency reduction in multi-GPU settings with graceful degradation under GPU failures.",
        "related_research": "Extends speculative decoding and LLM serving research toward adaptive draft selection and distributed execution.",
        "scope": "Multi-GPU speculative decoding evaluation with Llama-3-8B and selected draft models.",
        "limitations": "Speedups depend on draft quality, hardware topology, and workload mix. A public implementation URL was not attached to the site record at audit time despite the paper's release statement.",
        "resources": [
            {"label": "Official DOI record", "href": "https://doi.org/10.1109/isdfs69419.2026.11459120"},
        ],
        "related_pubs": [
            "adaptive-llm-inference-routing",
            "llmdebug-microservices-root-cause-analysis",
            "sla-aware-scheduling",
        ],
        "related_articles": [],
        "topics": [
            "efficient-llm-inference-distributed-ai",
        ],
        "ieee_cite": 'T. P. Patel, V. R. Soni, A. K. Padhy, S. R. K. V. Bayyavarapu, and M. Parikh, "Distributed Adaptive Speculative Decoding: Accelerating Large Language Model Inference With Context-Aware Draft Selection," in Proc. 2026 14th Int. Symp. Digital Forensics and Security (ISDFS), 2026, pp. 1-6, doi: 10.1109/isdfs69419.2026.11459120.',
        "apa_cite": "Patel, T. P., Soni, V. R., Padhy, A. K., Bayyavarapu, S. R. K. V., & Parikh, M. (2026). Distributed adaptive speculative decoding: Accelerating large language model inference with context-aware draft selection. In 2026 14th International Symposium on Digital Forensics and Security (ISDFS) (pp. 1-6). IEEE. https://doi.org/10.1109/isdfs69419.2026.11459120",
        "bibtex_key": "patel2026dasd",
        "bibtex_type": "inproceedings",
        "bibtex_fields": {
            "author": "Patel, Tejas Pravinbhai and Soni, Vinay R and Padhy, Amit Kumar and Bayyavarapu, Siva Rama Krishna Varma and Parikh, Milan",
            "title": "Distributed Adaptive Speculative Decoding: Accelerating Large Language Model Inference With Context-Aware Draft Selection",
            "booktitle": "2026 14th International Symposium on Digital Forensics and Security (ISDFS)",
            "year": "2026",
            "pages": "1--6",
            "publisher": "IEEE",
            "doi": "10.1109/isdfs69419.2026.11459120",
            "url": "https://doi.org/10.1109/isdfs69419.2026.11459120",
        },
        "description": "Distributed adaptive speculative decoding with context-aware draft selection for faster LLM inference.",
    },
    {
        "slug": "aintma-agentic-test-management",
        "status": "Preprint",
        "record_label": "arXiv preprint",
        "status_note": "arXiv:2607.20452; also recognized as AICCoNS 2026 Best Paper",
        "title": "AINTMA: Agentic AI Architecture for Autonomous Test Management with Generative Intelligence, Secure Cloud Communication and Adaptive Quality Analytics",
        "short_title": "AINTMA Agentic Test Management",
        "authors": [
            "Vinil Pasupuleti",
            "Shyalendar Reddy Allala",
            "Siva Rama Krishna Varma Bayyavarapu",
            "Shrey Tyagi",
            "Srinivasateja Songa",
        ],
        "venue_type": "preprint",
        "venue": "arXiv:2607.20452",
        "venue_short": "arXiv",
        "date": "2026-05-14",
        "date_iso": "2026-05-14",
        "pages": None,
        "doi": "10.48550/arXiv.2607.20452",
        "publisher": "arXiv",
        "same_as": [
            "https://arxiv.org/abs/2607.20452",
            "https://doi.org/10.48550/arXiv.2607.20452",
            "https://aiccons.com/awards/awardees/",
        ],
        "pdf": "https://arxiv.org/pdf/2607.20452",
        "keywords": [
            "agentic AI",
            "test management",
            "multi-agent systems",
            "reinforcement learning",
            "cloud security",
            "generative quality analytics",
        ],
        "abstract": "Modern software quality assurance demands intelligent, autonomous systems capable of adaptive decision-making across distributed cloud environments. This paper presents AINTMA (Agentic Intelligent Test Management Architecture), a multi-agent agentic AI system that transforms traditional test management into an autonomous quality intelligence ecosystem. AINTMA deploys six specialized AI agents (Test Discovery, Risk Assessment, Reinforcement Learning Prioritization, Execution Orchestration, Generative Quality Intelligence, and Cloud Security Monitor) coordinated through a secure multi-agent communication framework over a cloud-native microservices infrastructure. The Generative Quality Intelligence agent employs large language models to produce plain language quality narratives, defect risk summaries, and data-augmented test recommendations. The RL Prioritization agent models test selection as a Markov Decision Process, learning contextual policies from large-scale historical test execution data (47 features, rolling 36-month window). Secure cloud communication is enforced through a zero-trust API gateway with OAuth2/JWT authentication, encrypted inter-agent messaging, and multi-tenant isolation. Evaluation across 12 heterogeneous software projects over 18 months demonstrates: 88.4% test prioritization accuracy (APFD, vs. 51.2% random, 82.1% best commercial baseline); 43% test cycle time reduction; defect escape rate reduced from 8.3% to 2.1%; 340% ROI at 9-month payback. The agentic architecture scales to 50,000+ test cases with sub-400 ms response time, and the generative intelligence module achieves 4.3/5.0 developer usefulness rating. AINTMA demonstrates that agentic AI, combining autonomous multi-agent coordination, generative intelligence and secure smart connectivity, can fundamentally advance software quality management in cloud-scale enterprise environments.",
        "problem": "Traditional test management struggles to adapt prioritization, execution, and quality analytics across large, evolving cloud software portfolios.",
        "contributions": [
            "Six-agent AINTMA architecture for autonomous test management.",
            "RL-based test prioritization from historical execution features.",
            "Secure multi-agent cloud communication with generative quality analytics.",
        ],
        "methodology": "Evaluation across 12 heterogeneous software projects over 18 months, reporting APFD prioritization accuracy, cycle-time, defect escape, scalability, and developer usefulness ratings.",
        "findings": "Reported 88.4% APFD versus 51.2% random and 82.1% best commercial baseline, 43% cycle-time reduction, defect escape rate from 8.3% to 2.1%, sub-400 ms response at 50,000+ tests, and 4.3/5.0 usefulness rating.",
        "related_research": "Related to agentic AI for software quality, RL-based test prioritization, and secure multi-agent orchestration.",
        "scope": "arXiv publication describing an agentic test-management architecture and multi-project evaluation. Also recognized as AICCoNS 2026 Best Paper.",
        "limitations": "Reported industrial metrics should be interpreted in light of the study setting across 12 projects.",
        "resources": [
            {"label": "arXiv abstract", "href": "https://arxiv.org/abs/2607.20452"},
            {"label": "arXiv PDF", "href": "https://arxiv.org/pdf/2607.20452"},
            {"label": "AICCoNS awardees", "href": "https://aiccons.com/awards/awardees/"},
        ],
        "related_pubs": [
            "policy-compliant-multi-agent-orchestration",
            "autonomous-web-execution-agents",
            "self-supervised-software-defects",
        ],
        "related_articles": [],
        "topics": [
            "trustworthy-ai-agent-identity-governance",
            "asynchronous-ai-agents-mcp",
        ],
        "ieee_cite": 'V. Pasupuleti, S. R. Allala, S. R. K. V. Bayyavarapu, S. Tyagi, and S. Songa, "AINTMA: Agentic AI Architecture for Autonomous Test Management with Generative Intelligence, Secure Cloud Communication and Adaptive Quality Analytics," arXiv:2607.20452, 2026.',
        "apa_cite": "Pasupuleti, V., Allala, S. R., Bayyavarapu, S. R. K. V., Tyagi, S., & Songa, S. (2026). AINTMA: Agentic AI architecture for autonomous test management with generative intelligence, secure cloud communication and adaptive quality analytics. arXiv. https://doi.org/10.48550/arXiv.2607.20452",
        "bibtex_key": "pasupuleti2026aintma",
        "bibtex_type": "misc",
        "bibtex_fields": {
            "author": "Pasupuleti, Vinil and Allala, Shyalendar Reddy and Bayyavarapu, Siva Rama Krishna Varma and Tyagi, Shrey and Songa, Srinivasateja",
            "title": "{AINTMA}: Agentic {AI} Architecture for Autonomous Test Management with Generative Intelligence, Secure Cloud Communication and Adaptive Quality Analytics",
            "year": "2026",
            "eprint": "2607.20452",
            "archivePrefix": "arXiv",
            "primaryClass": "cs.AI",
            "doi": "10.48550/arXiv.2607.20452",
            "url": "https://arxiv.org/abs/2607.20452",
            "note": "AICCoNS 2026 Best Paper",
        },
        "description": "arXiv publication of AINTMA, a multi-agent architecture for autonomous test management with generative quality analytics and secure cloud communication.",
    },
    {
        "slug": "autonomous-web-execution-agents",
        "status": "Preprint",
        "record_label": "arXiv preprint",
        "status_note": "arXiv:2605.15281",
        "title": "Autonomous Intelligent Agents for Natural-Language-Driven Web Execution with Integrated Security Assurance",
        "short_title": "Natural-Language-Driven Web Execution Agents",
        "authors": [
            "Vinil Pasupuleti",
            "Siva Rama Krishna Varma Bayyavarapu",
            "Shrey Tyagi",
        ],
        "venue_type": "preprint",
        "venue": "arXiv:2605.15281",
        "venue_short": "arXiv",
        "date": "2026-05-14",
        "date_iso": "2026-05-14",
        "pages": None,
        "doi": "10.48550/arXiv.2605.15281",
        "publisher": "arXiv",
        "same_as": [
            "https://arxiv.org/abs/2605.15281",
            "https://doi.org/10.48550/arXiv.2605.15281",
        ],
        "pdf": "https://arxiv.org/pdf/2605.15281",
        "keywords": [
            "autonomous web agents",
            "natural-language testing",
            "selector generation",
            "security assurance",
            "browser automation",
            "agentic testing",
        ],
        "abstract": "Modern web test suites rot. A UI refactor breaks locators, a timing change causes race conditions, and within weeks developers abandon the suite entirely. This paper presents an AI-driven autonomous testing framework that addresses these failure modes through five integrated strategies—navigation reliability, context-aware selector generation, post-generation validation, smart wait injection, and failure learning—implemented over a containerised worker architecture that decouples orchestration from long-running browser execution. Evaluated across four production applications and 176 scenarios, the framework improves script generation success from 55% to 93%, achieves an 8× reduction in navigation failures, eliminates 80% of timing-related race conditions, and reduces test creation time by 75% compared to manual Selenium authoring. The framework extends naturally to security validation: testers describe attack scenarios in plain English—\"try accessing another user's invoice\"—which the agent converts to OWASP Top 10-aligned browser probes, detecting 85% of authentication bypass vulnerabilities and 95% of input validation flaws with false positive rates below 12%. Natural-language-driven security testing of this kind represents, to our knowledge, a novel contribution to the field.",
        "problem": "Web test suites degrade quickly when UI refactors break locators and timing changes introduce race conditions, increasing maintenance cost and reducing trust in automation.",
        "contributions": [
            "Five-strategy autonomous web execution framework for natural-language-driven testing.",
            "Containerised worker architecture separating orchestration from browser execution.",
            "Extension to natural-language security probes aligned with OWASP Top 10 checks.",
        ],
        "methodology": "Evaluation across four production applications and 176 scenarios, with cumulative strategy impact analysis and security-probe detection metrics.",
        "findings": "Reported script generation success improves from 55% to 93%; navigation failures drop 8×; timing-related race conditions fall by 80%; test creation time falls 75% versus manual Selenium authoring. Security probes report 85% authentication-bypass and 95% input-validation detection with false positives below 12%. Under a stricter 100% step-completion criterion, success is 71%.",
        "related_research": "Related to autonomous web agents, browser automation, and AI-assisted test generation, with an added security-assurance path.",
        "scope": "arXiv publication evaluated on four applications and 176 scenarios.",
        "limitations": "Success definitions matter: the paper reports both >=80% step completion (93%) and full completion (71%). Complex multi-step flows remain harder, and security validation is limited to browser-observable behaviors.",
        "resources": [
            {"label": "arXiv abstract", "href": "https://arxiv.org/abs/2605.15281"},
            {"label": "arXiv PDF", "href": "https://arxiv.org/pdf/2605.15281"},
        ],
        "related_pubs": [
            "aintma-agentic-test-management",
            "policy-compliant-multi-agent-orchestration",
            "tbivl-identity-verification",
        ],
        "related_articles": [],
        "topics": [
            "trustworthy-ai-agent-identity-governance",
            "asynchronous-ai-agents-mcp",
        ],
        "ieee_cite": 'V. Pasupuleti, S. R. K. V. Bayyavarapu, and S. Tyagi, "Autonomous Intelligent Agents for Natural-Language-Driven Web Execution with Integrated Security Assurance," arXiv:2605.15281, 2026.',
        "apa_cite": "Pasupuleti, V., Bayyavarapu, S. R. K. V., & Tyagi, S. (2026). Autonomous intelligent agents for natural-language-driven web execution with integrated security assurance. arXiv. https://doi.org/10.48550/arXiv.2605.15281",
        "bibtex_key": "pasupuleti2026webagents",
        "bibtex_type": "misc",
        "bibtex_fields": {
            "author": "Pasupuleti, Vinil and Bayyavarapu, Siva Rama Krishna Varma and Tyagi, Shrey",
            "title": "Autonomous Intelligent Agents for Natural-Language-Driven Web Execution with Integrated Security Assurance",
            "year": "2026",
            "eprint": "2605.15281",
            "archivePrefix": "arXiv",
            "primaryClass": "cs.CR",
            "doi": "10.48550/arXiv.2605.15281",
            "url": "https://arxiv.org/abs/2605.15281",
        },
        "description": "Natural-language-driven autonomous web execution agents with selector reliability strategies and OWASP-aligned security probes.",
    },
]

TOPIC_HUBS = [
    {
        "slug": "asynchronous-ai-agents-mcp",
        "title": "Asynchronous AI Agents and Model Context Protocol",
        "kicker": "Research topic",
        "summary": "Research on making tool-calling and MCP-style agents reliable in asynchronous, event-driven enterprise systems.",
        "challenges": [
            "Synchronous tool-calling assumptions break when enterprise work spans queues, workflows, and delayed completion events.",
            "Agents lose durable intent and correlation context across long-running operations.",
            "Operational pipelines need SLA-aware recovery without tightly coupling agents to every backend system.",
        ],
        "literature": "Foundational context includes event-driven and message-oriented enterprise integration, durable workflow execution, and the Model Context Protocol specification for tool-calling agents. Much MCP evaluation still emphasizes short-lived tool calls rather than delayed completion and correlation across enterprise systems.",
        "external_refs": [
            {"label": "Model Context Protocol specification", "href": "https://modelcontextprotocol.io/", "note": "Defines the tool/resource interaction model that MCP agents implement; my MCP papers address asynchronous enterprise completion beyond short synchronous tool calls."},
            {"label": "Hohpe and Woolf, Enterprise Integration Patterns", "href": "https://www.enterpriseintegrationpatterns.com/", "note": "Classic messaging and correlation patterns that motivate durable intent and event-correlated agent designs."},
            {"label": "OpenTelemetry specification", "href": "https://opentelemetry.io/docs/specs/otel/", "note": "Telemetry conventions used in incident-correlation and operations pipelines that MCP agents may consume."},
        ],
        "approaches": "My work emphasizes event-correlated execution context, resumable reasoning, MCP-based multi-agent operations pipelines, and policy/identity controls that keep agent actions auditable in enterprise environments.",
        "open_questions": [
            "How should MCP session state, idempotency keys, and correlation IDs be standardized for multi-day enterprise workflows?",
            "What evaluation suites best measure agent reliability under delayed events, partial failures, and duplicate deliveries?",
            "How can identity attestation and policy middleware compose cleanly with asynchronous agent resumptions?",
        ],
        "pubs": [
            "event-correlated-mcp-agents",
            "sla-aware-incident-routing",
            "policy-compliant-multi-agent-orchestration",
            "tbivl-identity-verification",
        ],
    },
    {
        "slug": "distributed-systems-reliability-aiops",
        "title": "Distributed Systems Reliability and AIOps",
        "kicker": "Research topic",
        "summary": "Research on journey-level reliability, incident correlation, feature-platform health, and AI-assisted operations.",
        "challenges": [
            "Component dashboards can look healthy while user journeys stall in asynchronous systems.",
            "Alert floods obscure high-impact incidents and delay triage.",
            "ML feature platforms fail through freshness and correctness faults that ordinary availability metrics miss.",
        ],
        "literature": "This area draws from site reliability engineering and SLO practice, incident management, log-based anomaly detection, microservices RCA, and AIOps. A recurring gap is connecting detection and routing decisions to explicit service-level impact and recovery validation.",
        "external_refs": [
            {"label": "Google Site Reliability Engineering", "href": "https://sre.google/sre-book/table-of-contents/", "note": "Foundational SLO, error-budget, and operational practice that service health engineering organizes around end-to-end journeys."},
            {"label": "OpenTelemetry documentation", "href": "https://opentelemetry.io/docs/", "note": "Observability standards underlying incident detection and AIOps evaluation settings."},
            {"label": "NIST SP 800-61 Rev. 2, Computer Security Incident Handling Guide", "href": "https://csrc.nist.gov/pubs/sp/800/61/r2/final", "note": "Incident-handling guidance related to triage, prioritization, and recovery processes."},
        ],
        "approaches": "Applicable work includes service health engineering around end-to-end promises, SLA-aware MCP incident routing, LLMDebug for microservices RCA, feature-platform reliability controls, and self-supervised defect representation learning.",
        "open_questions": [
            "Which journey-level SLIs best capture stranded asynchronous work across heterogeneous enterprise stacks?",
            "How should human review gates be designed when LLMs assemble incident or service-health narratives?",
            "Can feature freshness/correctness SLOs be standardized across feature stores without brittle, stack-specific instrumentation?",
        ],
        "pubs": [
            "service-health-engineering",
            "sla-aware-incident-routing",
            "llmdebug-microservices-root-cause-analysis",
            "feature-platform-reliability",
            "self-supervised-software-defects",
            "event-correlated-mcp-agents",
        ],
    },
    {
        "slug": "trustworthy-ai-agent-identity-governance",
        "title": "Trustworthy AI, Agent Identity, and Runtime Governance",
        "kicker": "Research topic",
        "summary": "Research on authenticating agents and services, enforcing runtime policy constraints, and governing multi-agent enterprise actions.",
        "challenges": [
            "Transport-layer security alone does not bind application-layer agent requests to verified identities.",
            "Multi-agent systems can optimize task utility while violating hard enterprise policy and audit requirements.",
            "Autonomous testing and quality agents need secure communication and bounded authority.",
        ],
        "literature": "Relevant work includes zero-trust architectures, attestation, authorization policy engines, constrained multi-agent decision-making, and secure agent communication. Prompt-injection defenses are necessary but incomplete without entity authenticity and runtime constraint enforcement.",
        "external_refs": [
            {"label": "NIST SP 800-207, Zero Trust Architecture", "href": "https://csrc.nist.gov/pubs/sp/800/207/final", "note": "Zero-trust principles that motivate continuous verification of agents and services beyond perimeter trust."},
            {"label": "Open Policy Agent documentation", "href": "https://www.openpolicyagent.org/docs/latest/", "note": "Policy-as-code engines that CAMCO-style runtime orchestration is designed to integrate with."},
            {"label": "OWASP Top 10", "href": "https://owasp.org/www-project-top-ten/", "note": "Common web application risks referenced by natural-language-driven security probe designs."},
        ],
        "approaches": "TBIVL targets application-layer identity verification and request-scoped authorization. CAMCO provides deployment-time constraint-aware orchestration. Related arXiv work explores secure agentic test management and natural-language-driven security probes.",
        "open_questions": [
            "What minimal attestation claims should MCP/tool-calling agents carry into enterprise service invocations?",
            "How can runtime constraint projection remain efficient as policy catalogs grow?",
            "How should audit trails represent negotiated multi-agent decisions for regulated environments?",
        ],
        "pubs": [
            "ai-code-generation-hitl-workflow",
            "tbivl-identity-verification",
            "policy-compliant-multi-agent-orchestration",
            "aintma-agentic-test-management",
            "autonomous-web-execution-agents",
            "cloudnative-database-security",
            "event-correlated-mcp-agents",
        ],
    },
    {
        "slug": "multi-tenant-cloud-orchestration",
        "title": "Multi-Tenant Cloud Orchestration and Enterprise Integration",
        "kicker": "Research topic",
        "summary": "Research on SLA-aware scheduling, secure multi-tenant platforms, and enterprise integration under shared capacity.",
        "challenges": [
            "Heterogeneous tenant SLAs collide under shared capacity and dynamic load.",
            "Fairness-oriented schedulers may still leave high cross-tenant latency disparity.",
            "Cloud-native shared platforms must balance security controls with operable performance.",
        ],
        "literature": "Classic real-time and proportional-share scheduling, multi-tenant fairness, and cloud-native database security architecture are central. The practical challenge is combining SLA compliance, fairness, and operational cost under one operable control policy.",
        "external_refs": [
            {"label": "Liu and Layland, Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment", "href": "https://doi.org/10.1145/321738.321743", "note": "Foundational real-time scheduling results that later SLA-aware and deadline-sensitive policies build upon."},
            {"label": "Waldspurger and Weihl, Lottery Scheduling", "href": "https://www.usenix.org/conference/osdi-94/lottery-scheduling-flexible-proportional-share-resource-management", "note": "Proportional-share scheduling ideas related to weighted multi-tenant allocation."},
            {"label": "CIS Amazon Web Services Foundations Benchmark", "href": "https://www.cisecurity.org/benchmark/amazon_web_services", "note": "Example cloud security configuration guidance relevant to defense-in-depth for shared cloud platforms."},
        ],
        "approaches": "SLA-FairSched uses slack-weighted prioritization for multi-tenant orchestration. Related work addresses cloud-native database defense-in-depth for shared elastic infrastructure.",
        "open_questions": [
            "How should slack-weighted policies incorporate dependency-aware workflow DAGs rather than single jobs?",
            "What observability signals are necessary to keep multi-tenant SLA controllers trustworthy?",
            "How do security layers and scheduling policies interact under bursty multi-tenant demand?",
        ],
        "pubs": [
            "sla-aware-scheduling",
            "cloudnative-database-security",
            "sla-aware-incident-routing",
        ],
    },
    {
        "slug": "efficient-llm-inference-distributed-ai",
        "title": "Efficient LLM Inference and Distributed AI Systems",
        "kicker": "Research topic",
        "summary": "Research on adaptive routing and speculative decoding for efficient large language model inference across distributed GPU resources.",
        "challenges": [
            "Static routing wastes capacity across heterogeneous GPU tiers and request complexities.",
            "Fixed draft models limit speculative decoding across diverse workloads.",
            "Serving systems must jointly manage latency, cost, SLO compliance, and failure modes.",
        ],
        "literature": "Speculative decoding, LLM serving systems, and adaptive request routing form the core literature. Foundational speculative decoding work showed draft-then-verify speedups; later systems explore distributed execution, draft selection, and serving efficiency under production constraints.",
        "external_refs": [
            {"label": "Leviathan et al., Fast Inference from Transformers via Speculative Decoding", "href": "https://arxiv.org/abs/2211.17192", "note": "Foundational speculative decoding result that later adaptive and distributed draft strategies extend."},
            {"label": "Chen et al., Accelerating Large Language Model Decoding with Speculative Sampling", "href": "https://arxiv.org/abs/2302.01318", "note": "Early speculative sampling work related to draft verification for faster decoding."},
            {"label": "Yu et al., Orca: A Distributed Serving System for Transformer-Based Generative Models (OSDI 2022)", "href": "https://www.usenix.org/conference/osdi22/presentation/yu", "note": "Distributed LLM serving system context for multi-GPU inference efficiency."},
        ],
        "approaches": "My applicable publications study reinforcement-learning based multi-tier inference routing and distributed adaptive speculative decoding with context-aware draft selection.",
        "open_questions": [
            "How should routers generalize across changing model catalogs and cost regimes?",
            "What acceptance-rate signals best drive adaptive speculation length under mixed workloads?",
            "How should fault-tolerant speculative pipelines degrade when draft or verify GPUs fail?",
        ],
        "pubs": [
            "adaptive-llm-inference-routing",
            "distributed-adaptive-speculative-decoding",
        ],
    },
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def author_meta(authors: list[str]) -> str:
    return "\n".join(f'    <meta name="citation_author" content="{esc(a)}" />' for a in authors)


def author_jsonld(authors: list[str]) -> str:
    items = []
    for a in authors:
        if a == PERSON["name"] or a == "Siva Bayyavarapu":
            items.append(
                {
                    "@type": "Person",
                    "name": PERSON["name"],
                    "url": PERSON["url"],
                    "sameAs": [PERSON["orcid"], PERSON["scholar"]],
                    "identifier": PERSON["orcid"],
                }
            )
        else:
            items.append({"@type": "Person", "name": a})
    return json.dumps(items, indent=6)[1:-1]


def bibtex_block(pub: dict) -> str:
    lines = [f"@{pub['bibtex_type']}{{{pub['bibtex_key']},"]
    for key, value in pub["bibtex_fields"].items():
        lines.append(f"  {key} = {{{value}}},")
    lines[-1] = lines[-1].rstrip(",")
    lines.append("}")
    return "\n".join(lines)


def byline(authors: list[str]) -> str:
    return " · ".join(authors)


def list_items(items: list[str]) -> str:
    return "\n".join(f"          <li>{esc(i)}</li>" for i in items)


def status_label(pub: dict) -> str:
    return pub.get(
        "record_label",
        "IEEE published" if pub.get("venue_type") != "preprint" else "arXiv preprint",
    )


def related_pub_links(slugs: list[str], pubs_by_slug: dict) -> str:
    out = []
    for slug in slugs:
        pub = pubs_by_slug[slug]
        out.append(
            f'          <li><a href="{esc(slug)}.html">{esc(pub["title"])}</a>'
            f' <span class="meta-pill">{esc(pub["venue_short"])}</span></li>'
        )
    return "\n".join(out)


def related_article_links(items: list[dict]) -> str:
    if not items:
        return "          <li>No related technical articles linked yet.</li>"
    return "\n".join(
        f'          <li><a href="{esc(i["href"])}">{esc(i["label"])}</a></li>' for i in items
    )


def resource_links(items: list[dict]) -> str:
    if not items:
        return "          <li>No authorized public manuscript, code, or dataset URL is attached to this record yet.</li>"
    return "\n".join(
        f'          <li><a href="{esc(i["href"])}" target="_blank" rel="noopener noreferrer">{esc(i["label"])}</a></li>'
        for i in items
    )


def topic_links(slugs: list[str]) -> str:
    titles = {t["slug"]: t["title"] for t in TOPIC_HUBS}
    return "\n".join(
        f'          <li><a href="topics/{esc(s)}.html">{esc(titles[s])}</a></li>' for s in slugs
    )


def venue_meta(pub: dict) -> str:
    if pub["venue_type"] == "journal":
        return f'    <meta name="citation_journal_title" content="{esc(pub["venue"])}" />'
    if pub["venue_type"] == "preprint":
        return f'    <meta name="citation_technical_report_institution" content="arXiv" />'
    return f'    <meta name="citation_conference_title" content="{esc(pub["venue"])}" />'


def render_publication(pub: dict, pubs_by_slug: dict) -> str:
    canonical = f"https://sivabayyavarapu.com/research/{pub['slug']}.html"
    doi_url = f"https://doi.org/{pub['doi']}" if pub.get("doi") else pub["same_as"][0]
    pdf_meta = (
        f'\n    <meta name="citation_pdf_url" content="{esc(pub["pdf"])}" />' if pub.get("pdf") else ""
    )
    pages_meta = (
        f'\n    <meta name="citation_firstpage" content="{esc(pub["pages"].split("-")[0])}" />\n'
        f'    <meta name="citation_lastpage" content="{esc(pub["pages"].split("-")[-1])}" />'
        if pub.get("pages")
        else ""
    )
    # Google Scholar prefers YYYY/MM/DD when available.
    citation_date = pub["date_iso"].replace("-", "/")
    publisher_name = pub.get("publisher") or ("arXiv" if pub["venue_type"] == "preprint" else "IEEE")

    is_part_of = {
        "@type": "Periodical" if pub["venue_type"] == "journal" else "CreativeWork",
        "name": pub["venue"],
    }
    identifiers = [{"@type": "PropertyValue", "propertyID": "doi", "value": pub["doi"]}]
    encoding = []
    if pub.get("pdf"):
        encoding.append(
            {
                "@type": "MediaObject",
                "contentUrl": pub["pdf"],
                "encodingFormat": "application/pdf",
            }
        )

    authors_ld = []
    for a in pub["authors"]:
        if a in (PERSON["name"], "Siva Bayyavarapu"):
            authors_ld.append(
                {
                    "@type": "Person",
                    "name": PERSON["name"],
                    "url": PERSON["url"],
                    "sameAs": [PERSON["orcid"], PERSON["scholar"]],
                    "identifier": {
                        "@type": "PropertyValue",
                        "propertyID": "ORCID",
                        "value": "0009-0003-7695-4492",
                    },
                }
            )
        else:
            authors_ld.append({"@type": "Person", "name": a})

    scholarly = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "@id": canonical,
        "headline": pub["title"],
        "name": pub["title"],
        "abstract": pub["abstract"],
        "keywords": pub["keywords"],
        "datePublished": pub["date_iso"],
        "author": authors_ld,
        "publisher": {"@type": "Organization", "name": publisher_name},
        "isPartOf": is_part_of,
        "identifier": identifiers,
        "url": canonical,
        "mainEntityOfPage": canonical,
        "sameAs": pub["same_as"],
        "inLanguage": "en",
        "creativeWorkStatus": "Preprint" if pub["venue_type"] == "preprint" else "Published",
    }
    if pub.get("pages"):
        scholarly["pagination"] = pub["pages"]
    if encoding:
        scholarly["encoding"] = encoding

    person_ld = {
        "@context": "https://schema.org",
        "@type": "Person",
        "@id": PERSON["url"] + "#person",
        "name": PERSON["name"],
        "alternateName": PERSON["alternateName"],
        "url": PERSON["url"],
        "email": PERSON["email"],
        "sameAs": [PERSON["orcid"], PERSON["scholar"]],
        "identifier": {
            "@type": "PropertyValue",
            "propertyID": "ORCID",
            "value": "0009-0003-7695-4492",
        },
    }

    official_btn = "Author manuscript" if str(pub.get("doi", "")).startswith("10.48550/") else "Publisher record"
    official_href = pub["same_as"][0] if str(pub.get("doi", "")).startswith("10.48550/") else doi_url
    pdf_btn = (
        f'\n          <a class="btn btn-secondary" href="{esc(pub["pdf"])}" target="_blank" rel="noopener noreferrer">PDF</a>'
        if pub.get("pdf")
        else ""
    )

    findings_heading = pub.get("findings_heading", "Findings")
    if findings_heading == "Experimental findings":
        findings_heading = "Findings"
    elif findings_heading == "Key Insights and Practical Implications":
        findings_heading = "Key insights"

    limitations_text = pub["limitations"]
    if pub.get("scope"):
        limitations_text = f'{pub["scope"]} {pub["limitations"]}'

    related_articles_html = ""
    if pub.get("related_articles"):
        related_articles_html = f"""
        <section>
          <h2>Related writing</h2>
          <ul class="research-list">
{related_article_links(pub["related_articles"])}
          </ul>
        </section>"""

    status_line = ""
    if pub["venue_type"] == "preprint":
        status_line = f'<p class="pub-status-quiet">{esc(pub.get("record_label", "arXiv preprint"))} · {esc(pub["status_note"])}</p>'
    elif pub.get("status_note"):
        status_line = f'<p class="pub-status-quiet">{esc(pub["status_note"])}</p>'

    keyword_line = " · ".join(pub["keywords"])

    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{esc(pub["short_title"])} | Siva Bayyavarapu</title>
    <meta name="description" content="{esc(pub["description"])}" />
    <meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large" />
    <link rel="canonical" href="{esc(canonical)}" />
    <meta name="citation_title" content="{esc(pub["title"])}" />
{author_meta(pub["authors"])}
    <meta name="citation_publication_date" content="{esc(citation_date)}" />
{venue_meta(pub)}
    <meta name="citation_doi" content="{esc(pub["doi"])}" />
    <meta name="citation_publisher" content="{esc(publisher_name)}" />
    <meta name="citation_language" content="en" />
    <meta name="citation_abstract_html_url" content="{esc(canonical)}" />{pdf_meta}{pages_meta}
    <meta name="keywords" content="{esc(", ".join(pub["keywords"]))}" />
    <meta property="og:type" content="article" />
    <meta property="og:url" content="{esc(canonical)}" />
    <meta property="og:title" content="{esc(pub["title"])}" />
    <meta property="og:description" content="{esc(pub["description"])}" />
    <meta name="twitter:card" content="summary" />
    <meta name="twitter:title" content="{esc(pub["short_title"])}" />
    <meta name="twitter:description" content="{esc(pub["description"])}" />
    <link rel="icon" href="../assets/profile-photo.jpg" type="image/jpeg" />
    <link rel="stylesheet" href="../assets/styles.css" />
    <script type="application/ld+json">
{json.dumps(scholarly, indent=2)}
    </script>
    <script type="application/ld+json">
{json.dumps(person_ld, indent=2)}
    </script>
  </head>
  <body>
    <a class="skip-link" href="#main-content">Skip to content</a>
    <header class="topbar" id="site-header"></header>
    <main class="wrap page-content" id="main-content">
      <article class="card publication-page" itemscope itemtype="https://schema.org/ScholarlyArticle">
        <p class="blog-back"><a href="index.html">← Research index</a></p>
        <p class="section-kicker">{esc(pub["venue_short"])}</p>
        {status_line}
        <h1 itemprop="headline">{esc(pub["title"])}</h1>
        <p class="publication-byline" itemprop="author">{esc(byline(pub["authors"]))}</p>
        <p class="publication-venue">{esc(pub["venue"])}{" · pp. " + esc(pub["pages"]) if pub.get("pages") else ""} · {esc(pub["date"])}</p>
        <div class="paper-actions">
          <a class="btn btn-primary" href="{esc(official_href)}" target="_blank" rel="noopener noreferrer">{esc(official_btn)}</a>
          <a class="btn btn-secondary" href="citations/{esc(pub["slug"])}.bib" download>BibTeX</a>{pdf_btn}
        </div>
        <section>
          <h2>Abstract</h2>
          <p itemprop="abstract">{esc(pub["abstract"])}</p>
        </section>
        <section>
          <h2>Problem</h2>
          <p>{esc(pub["problem"])}</p>
        </section>
        <section>
          <h2>Contributions</h2>
          <ul class="research-list">
{list_items(pub["contributions"])}
          </ul>
        </section>
        <section>
          <h2>Approach</h2>
          <p>{esc(pub["methodology"])}</p>
        </section>
        <section>
          <h2>{esc(findings_heading)}</h2>
          <p>{esc(pub["findings"])}</p>
        </section>
        <section>
          <h2>Related work</h2>
          <p>{esc(pub["related_research"])}</p>
        </section>
        <section>
          <h2>Limitations</h2>
          <p>{esc(limitations_text)}</p>
        </section>
        <p class="keyword-line"><span>Keywords</span> {esc(keyword_line)}</p>
        <section>
          <h2>Resources</h2>
          <ul class="research-list">
{resource_links(pub["resources"])}
          </ul>
        </section>
        <section>
          <h2>Related publications</h2>
          <ul class="research-list">
{related_pub_links(pub["related_pubs"], pubs_by_slug)}
          </ul>
        </section>{related_articles_html}
        <section>
          <h2>Topics</h2>
          <ul class="research-list">
{topic_links(pub["topics"])}
          </ul>
        </section>
        <section class="citation-panel" data-citation-panel>
          <h2>Cite</h2>
          <div class="citation-format" data-cite-format="ieee">
            <h3>IEEE</h3>
            <p data-cite-text>{esc(pub["ieee_cite"])}</p>
            <button class="btn btn-secondary copy-citation" type="button" data-copy-cite>Copy IEEE</button>
          </div>
          <div class="citation-format" data-cite-format="apa">
            <h3>APA</h3>
            <p data-cite-text>{esc(pub["apa_cite"])}</p>
            <button class="btn btn-secondary copy-citation" type="button" data-copy-cite>Copy APA</button>
          </div>
          <div class="citation-format" data-cite-format="bibtex">
            <h3>BibTeX</h3>
            <pre class="bibtex-block" data-cite-text>{esc(bibtex_block(pub))}</pre>
            <button class="btn btn-secondary copy-citation" type="button" data-copy-cite>Copy BibTeX</button>
          </div>
          <p class="doi-line">DOI: <a href="{esc(doi_url)}" itemprop="sameAs">{esc(pub["doi"])}</a></p>
        </section>
      </article>
    </main>
    <footer class="site-footer"><div class="wrap footer-inner"><p>© 2026 Siva Bayyavarapu</p><p><a href="../index.html">Home</a> · <a href="index.html">Research</a> · <a href="../blog/index.html">Writing</a></p></div></footer>
    <script src="../assets/site.js"></script>
  </body>
</html>
"""


def render_topic(hub: dict, pubs_by_slug: dict) -> str:
    canonical = f"https://sivabayyavarapu.com/research/topics/{hub['slug']}.html"
    pub_cards = []
    for slug in hub["pubs"]:
        pub = pubs_by_slug[slug]
        pub_cards.append(
            f"""          <article class="topic-pub-card">
            <p class="meta-pill">{esc(pub["venue_short"])}</p>
            <h3><a href="../{esc(slug)}.html">{esc(pub["title"])}</a></h3>
            <p>{esc(pub["description"])}</p>
          </article>"""
        )
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{esc(hub["title"])} | Research | Siva Bayyavarapu</title>
    <meta name="description" content="{esc(hub["summary"])}" />
    <meta name="robots" content="index,follow" />
    <link rel="canonical" href="{esc(canonical)}" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="{esc(canonical)}" />
    <meta property="og:title" content="{esc(hub["title"])}" />
    <meta property="og:description" content="{esc(hub["summary"])}" />
    <link rel="icon" href="../../assets/profile-photo.jpg" type="image/jpeg" />
    <link rel="stylesheet" href="../../assets/styles.css" />
    <script type="application/ld+json">
{json.dumps({
      "@context": "https://schema.org",
      "@type": "CollectionPage",
      "name": hub["title"],
      "description": hub["summary"],
      "url": canonical,
      "isPartOf": {"@type": "WebSite", "name": "Siva Bayyavarapu", "url": "https://sivabayyavarapu.com/"},
      "author": {"@type": "Person", "name": PERSON["name"], "url": PERSON["url"], "identifier": PERSON["orcid"]},
    }, indent=2)}
    </script>
  </head>
  <body>
    <a class="skip-link" href="#main-content">Skip to content</a>
    <header class="topbar" id="site-header"></header>
    <main class="wrap page-content" id="main-content">
      <article class="card publication-page topic-hub">
        <p class="blog-back"><a href="../index.html">← Research index</a></p>
        <p class="section-kicker">{esc(hub["kicker"])}</p>
        <h1>{esc(hub["title"])}</h1>
        <p class="lead-muted">{esc(hub["summary"])}</p>
        <section>
          <h2>Research challenges</h2>
          <ul class="research-list">
{list_items(hub["challenges"])}
          </ul>
        </section>
        <section>
          <h2>Relevant literature</h2>
          <p>{esc(hub["literature"])}</p>
          <ul class="research-list">
{chr(10).join(f'            <li><a href="{esc(r["href"])}" target="_blank" rel="noopener noreferrer">{esc(r["label"])}</a>: {esc(r["note"])}</li>' for r in hub.get("external_refs", []))}
          </ul>
        </section>
        <section>
          <h2>Approaches in this work</h2>
          <p>{esc(hub["approaches"])}</p>
        </section>
        <section>
          <h2>Open questions</h2>
          <ul class="research-list">
{list_items(hub["open_questions"])}
          </ul>
        </section>
        <section>
          <h2>Publications</h2>
          <div class="topic-pub-grid">
{chr(10).join(pub_cards)}
          </div>
        </section>
      </article>
    </main>
    <footer class="site-footer"><div class="wrap footer-inner"><p>© 2026 Siva Bayyavarapu</p><p><a href="../../index.html">Home</a> · <a href="../index.html">Research</a> · <a href="../../blog/index.html">Writing</a></p></div></footer>
    <script src="../../assets/site.js"></script>
  </body>
</html>
"""


def render_research_index(pubs_by_slug: dict) -> str:
    magazine_pubs = [p for p in PUBLICATIONS if p["venue_type"] == "journal"]
    conference_pubs = [p for p in PUBLICATIONS if p["venue_type"] == "conference"]
    arxiv_pubs = [p for p in PUBLICATIONS if p["venue_type"] == "preprint"]

    def academic_entries(items: list[dict]) -> str:
        out = []
        for pub in items:
            doi = pub["doi"]
            if doi.startswith("10.48550/"):
                ext = f'<a href="https://doi.org/{esc(doi)}" target="_blank" rel="noopener noreferrer">arXiv</a>'
            else:
                ext = f'<a href="https://doi.org/{esc(doi)}" target="_blank" rel="noopener noreferrer">DOI</a>'
            authors = ", ".join(pub["authors"])
            venue_line = pub["venue_short"]
            year = (pub.get("date_iso") or pub.get("date") or "")[:4]
            if year.isdigit() and year not in venue_line:
                venue_line = f"{venue_line}, {year}"
            elif pub.get("date") and pub["date"] not in venue_line and not year.isdigit():
                venue_line = f"{venue_line}, {pub['date']}"
            out.append(
                f"""          <li class="academic-pub">
            <p class="academic-pub-title"><a href="{esc(pub["slug"])}.html">{esc(pub["title"])}</a></p>
            <p class="academic-pub-authors">{esc(authors)}</p>
            <p class="academic-pub-venue">{esc(venue_line)}</p>
            <p class="academic-pub-links"><a href="{esc(pub["slug"])}.html">Details</a> · {ext} · <a href="citations/{esc(pub["slug"])}.bib" download>BibTeX</a></p>
          </li>"""
            )
        return "\n".join(out)

    topic_links_html = "\n".join(
        f'          <li><a href="topics/{esc(t["slug"])}.html">{esc(t["title"])}</a></li>'
        for t in TOPIC_HUBS
    )

    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Research | Siva Bayyavarapu</title>
    <meta name="description" content="Research by Siva Rama Krishna Varma Bayyavarapu on asynchronous AI agents, distributed systems reliability, trustworthy AI governance, multi-tenant cloud orchestration, and efficient LLM inference." />
    <meta name="robots" content="index,follow" />
    <script>
      (function () {{
        var path = location.pathname || "";
        if (/\\/index\\.html$/i.test(path)) {{
          location.replace(path.replace(/index\\.html$/i, "") + location.search + location.hash);
        }}
      }})();
    </script>
    <link rel="canonical" href="https://sivabayyavarapu.com/research/" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="https://sivabayyavarapu.com/research/" />
    <meta property="og:title" content="Research | Siva Bayyavarapu" />
    <meta property="og:description" content="Publications on enterprise AI agents, reliability, identity governance, and cloud orchestration." />
    <link rel="icon" href="../assets/profile-photo.jpg" type="image/jpeg" />
    <link rel="stylesheet" href="../assets/styles.css" />
    <script type="application/ld+json">
{json.dumps({
      "@context": "https://schema.org",
      "@type": "CollectionPage",
      "name": "Research Publications and Topics",
      "url": "https://sivabayyavarapu.com/research/",
      "about": [
        "Asynchronous AI Agents and Model Context Protocol",
        "Distributed Systems Reliability and AIOps",
        "Trustworthy AI, Agent Identity, and Runtime Governance",
        "Multi-Tenant Cloud Orchestration and Enterprise Integration",
        "Efficient LLM Inference and Distributed AI Systems",
      ],
      "author": {
        "@type": "Person",
        "name": PERSON["name"],
        "url": PERSON["url"],
        "sameAs": [PERSON["orcid"], PERSON["scholar"]],
      },
    }, indent=2)}
    </script>
  </head>
  <body>
    <a class="skip-link" href="#main-content">Skip to content</a>
    <header class="topbar" id="site-header"></header>
    <main class="wrap page-content" id="main-content">
      <section class="card publication-page research-index-page">
        <p class="blog-back"><a href="/#publications">← Homepage</a></p>
        <h1>Research</h1>
        <p class="lead-muted">I study how enterprise integration and cloud platforms behave under asynchronous work, multi-tenant load, and agent-mediated automation. Current themes include MCP-style agents, service health and AIOps, identity and policy for agent-to-service calls, SLA-aware scheduling, and efficient LLM inference.</p>
        <div class="research-profiles research-profiles-quiet">
          <div>
            <a href="{esc(PERSON["scholar"])}" target="_blank" rel="noopener noreferrer">Google Scholar</a>
            <a href="{esc(PERSON["orcid"])}" target="_blank" rel="noopener noreferrer">ORCID</a>
            <a href="https://www.researchgate.net/profile/Siva-Rama-Krishna-Varma-Bayyavarapu?ev=prf_overview" target="_blank" rel="noopener noreferrer">ResearchGate</a>
          </div>
        </div>
        <section>
          <h2>Topics</h2>
          <ul class="topic-link-list">
{topic_links_html}
          </ul>
        </section>
        <section>
          <h2>Magazine articles</h2>
          <ol class="academic-pub-list">
{academic_entries(magazine_pubs)}
          </ol>
        </section>
        <section>
          <h2>Peer-reviewed conference papers</h2>
          <ol class="academic-pub-list">
{academic_entries(conference_pubs)}
          </ol>
        </section>
        <section>
          <h2>arXiv preprints</h2>
          <ol class="academic-pub-list">
{academic_entries(arxiv_pubs)}
          </ol>
        </section>
      </section>
    </main>
    <footer class="site-footer"><div class="wrap footer-inner"><p>© 2026 Siva Bayyavarapu</p><p><a href="../index.html">Home</a> · <a href="../blog/index.html">Writing</a></p></div></footer>
    <script src="../assets/site.js"></script>
  </body>
</html>
"""


def main() -> None:
    CITATIONS.mkdir(parents=True, exist_ok=True)
    TOPICS.mkdir(parents=True, exist_ok=True)
    pubs_by_slug = {p["slug"]: p for p in PUBLICATIONS}

    for pub in PUBLICATIONS:
        (RESEARCH / f"{pub['slug']}.html").write_text(
            render_publication(pub, pubs_by_slug), encoding="utf-8"
        )
        (CITATIONS / f"{pub['slug']}.bib").write_text(bibtex_block(pub) + "\n", encoding="utf-8")

    for hub in TOPIC_HUBS:
        (TOPICS / f"{hub['slug']}.html").write_text(
            render_topic(hub, pubs_by_slug), encoding="utf-8"
        )

    (RESEARCH / "index.html").write_text(render_research_index(pubs_by_slug), encoding="utf-8")

    # Persist machine-readable inventory for sitemap/llms generation and audit.
    inventory = {
        "generated": "2026-12-02",
        "publications": [
            {
                "slug": p["slug"],
                "title": p["title"],
                "status": p["status"],
                "doi": p["doi"],
                "url": f"https://sivabayyavarapu.com/research/{p['slug']}.html",
                "pdf": p.get("pdf"),
            }
            for p in PUBLICATIONS
        ],
        "topics": [
            {
                "slug": t["slug"],
                "title": t["title"],
                "url": f"https://sivabayyavarapu.com/research/topics/{t['slug']}.html",
            }
            for t in TOPIC_HUBS
        ],
    }
    (RESEARCH / "inventory.json").write_text(json.dumps(inventory, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {len(PUBLICATIONS)} publications and {len(TOPIC_HUBS)} topic hubs.")


if __name__ == "__main__":
    main()
