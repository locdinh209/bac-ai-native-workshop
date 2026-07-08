# LLM Wiki Schema: B2B Customer Sentiment & Strategic Trends

This document defines the architecture, directory conventions, and metadata standards for the Home Depot Pro Customer Sentiment LLM-Wiki.

---

## 1. Directory Scaffolding

The wiki directory structure is organized into raw inputs, dynamic synthesis categories, and metadata files:

```text
wiki/
├── SCHEMA.md              # This conventions and configuration file
├── index.md               # Catalog of wiki pages grouped by category
├── log.md                 # Chronological edit history
├── raw/                   # Layer 1: Immutable source material
│   ├── articles/          # External clips, industry blogs
│   ├── papers/            # Industry whitepapers, PDFs
│   ├── transcripts/       # Survey interview notes
│   └── assets/            # Diagrams and infographics
├── strategic-reports/     # Layer 2: Synthesized B2B analytical reports
├── data-contracts/        # Layer 2: Data cleaning specs and contracts
├── security-governance/   # Layer 2: Vulnerability reports and mitigation guidelines
└── _archive/              # Layer 3: Superseded pages
```

---

## 2. Dynamic Categories (Layer 2)

*   **`strategic-reports/`**: Synthesized analytical reports mapping customer feedback trends and contractor loyalty at Home Depot.
*   **`data-contracts/`**: Formal specifications of database schemas, data types, and cleaning constraints (e.g. CSAT rating boundaries).
*   **`security-governance/`**: Policies and code verification guidelines for PII masking, SQL injection defense, and prompt injection safety.

---

## 3. Metadata Standards (Frontmatter)

Every synthesized wiki page must start with the following frontmatter block:

```yaml
---
title: Page Title
created: YYYY-MM-DD
updated: YYYY-MM-DD
category: <category-directory-name>
tags: [tag1, tag2]
sources: [raw/transcripts/source-file.md]
confidence: high | medium | low
---
```

---

## 4. Tag Taxonomy

*   `#pro-sentiment` - Home Depot B2B customer sentiment analysis
*   `#delivery-sla` - Shipping and job-site delivery SLA rules
*   `#data-quality` - CSAT rating boundaries and NaN cleaning
*   `#security` - PII masking, SQL injection, prompt injection defenses
*   `#action-plan` - Strategic recommendations for winning the Pro
