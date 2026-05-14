"""
Mock private company data for NexaCorp Inc.
Each section is tagged with its DataCategory for RBAC enforcement.
"""

from rbac import DataCategory

COMPANY_DATA: dict[DataCategory, str] = {

    # ── Company Overview (all roles) ─────────────────────────────────────────
    DataCategory.COMPANY_OVERVIEW: """
## NexaCorp Inc. — Company Overview

**Founded:** 2015  |  **HQ:** San Francisco, CA  |  **Employees:** 420  |  **Industry:** B2B SaaS

### Mission
Empower mid-market businesses with intelligent workflow automation, reducing operational overhead by up to 60%.

### Products
- **NexaFlow** — core workflow automation platform (flagship, 78% of revenue)
- **NexaInsight** — embedded analytics add-on (launched Q1 2024)
- **NexaConnect** — third-party integration marketplace (beta, Q3 2024)

### Key Customers
Over 1,200 active customers in 34 countries. Top verticals: healthcare (28%), logistics (22%), financial services (19%).

### Recent Milestones
- Q4 2024: Crossed $50M ARR milestone
- March 2025: Closed Series C round ($75M led by Sequoia)
- Recognized in Gartner Magic Quadrant for Workflow Automation (Visionary, 2025)

### Leadership Team
- CEO: Alexandra Chen  |  CFO: Marcus Webb  |  CTO: Rohan Desai
- VP Sales: Natalie Brooks  |  VP Marketing: Kevin Tran  |  VP HR: Sandra Obi
""",

    # ── Financial Reports (Finance + C-Level) ────────────────────────────────
    DataCategory.FINANCIAL_REPORTS: """
## NexaCorp — Financial Reports (CONFIDENTIAL)

### Q1 2025 Income Statement
| Metric            | Q1 2025      | Q1 2024      | YoY Growth |
|-------------------|-------------|-------------|------------|
| Total Revenue     | $14.2M      | $9.8M       | +44.9%     |
| Subscription ARR  | $13.1M      | $8.7M       | +50.6%     |
| Professional Svcs | $1.1M       | $1.1M       | +0.0%      |
| COGS              | $3.4M       | $2.6M       | +30.8%     |
| Gross Profit      | $10.8M      | $7.2M       | +50.0%     |
| Gross Margin      | 76.1%       | 73.5%       | +2.6pp     |
| R&D Expense       | $3.9M       | $3.0M       | +30.0%     |
| S&M Expense       | $4.1M       | $3.2M       | +28.1%     |
| G&A Expense       | $1.2M       | $1.0M       | +20.0%     |
| Total OpEx        | $9.2M       | $7.2M       | +27.8%     |
| EBITDA            | $1.6M       | $0.0M       | N/A        |
| Net Income (Loss) | $0.9M       | ($1.1M)     | +182%      |

### Q4 2024 Summary
- Revenue: $13.6M (+41% YoY), ARR at $50.8M
- First quarter of GAAP profitability; Net income $0.4M
- Operating cash flow: $2.1M

### Full Year 2024 Summary
- Revenue: $49.2M (+38% YoY)
- Net loss: ($2.8M) — improved from ($5.4M) in 2023
- Cash & equivalents at Dec 31, 2024: $18.3M

### Balance Sheet Highlights (Mar 31, 2025)
- Cash & Equivalents: $87.4M (includes Series C proceeds)
- Accounts Receivable: $6.2M
- Total Assets: $102.1M
- Total Debt: $5.0M (convertible note)
- Total Equity: $89.7M

### 2025 Financial Guidance
- Full-year revenue target: $62–65M
- Gross margin target: 76–78%
- Adjusted EBITDA positive for all 4 quarters
- Net Revenue Retention (NRR): 118%
""",

    # ── Marketing Expenses (Finance + Marketing + C-Level) ───────────────────
    DataCategory.MARKETING_EXPENSES: """
## NexaCorp — Marketing Expenses (CONFIDENTIAL)

### Q1 2025 Marketing Budget & Actuals
| Category                  | Q1 Budget | Q1 Actual | Variance  |
|---------------------------|-----------|-----------|-----------|
| Digital Advertising       | $620K     | $594K     | -$26K ✅  |
| Content & SEO             | $180K     | $175K     | -$5K ✅   |
| Events & Conferences      | $310K     | $342K     | +$32K ⚠️  |
| Product Marketing         | $140K     | $138K     | -$2K ✅   |
| Brand & Creative          | $95K      | $91K      | -$4K ✅   |
| PR & Communications       | $75K      | $73K      | -$2K ✅   |
| Partner / Channel Mktg    | $120K     | $115K     | -$5K ✅   |
| Marketing Ops & Tools     | $85K      | $88K      | +$3K ⚠️   |
| **TOTAL**                 | **$1.625M** | **$1.616M** | **-$9K** |

### Top Digital Spend Channels (Q1 2025)
- Google Ads: $228K (38% of digital budget) — CPL $142, MQL → SQL 22%
- LinkedIn Ads: $189K (32%) — CPL $210, MQL → SQL 31% (highest quality)
- G2 & Capterra: $97K (16%) — CPL $88, review-driven demand
- Meta Ads: $80K (14%) — top-of-funnel brand awareness only

### Key Events Q1 2025
- SaaStr Annual (Feb): $128K spend, 47 SQLs generated, 3 closed deals ($210K ACV)
- Gartner IT Symposium (Mar): $112K spend, 29 SQLs, 2 closed ($180K ACV)
- Internal Webinar Series: $12K, 1,240 registrants, 89 MQLs

### 2025 Annual Marketing Budget: $7.2M
- Digital/Performance: 40% ($2.88M)
- Events & Field: 22% ($1.58M)
- Content & Inbound: 14% ($1.01M)
- Product Marketing: 10% ($720K)
- Brand & Creative: 8% ($576K)
- Other (PR, Tools, Partner): 6% ($432K)

### Pipeline Attribution (Q1 2025)
- Marketing-sourced pipeline: $18.4M
- Marketing-influenced pipeline: $32.1M
- CAC (blended): $8,400  |  LTV:CAC ratio: 6.2x
""",

    # ── Employee Data (HR + C-Level) ─────────────────────────────────────────
    DataCategory.EMPLOYEE_DATA: """
## NexaCorp — Employee Data (STRICTLY CONFIDENTIAL)

### Headcount Summary (April 2025)
| Department        | Headcount | Open Reqs | Attrition (TTM) |
|-------------------|-----------|-----------|-----------------|
| Engineering       | 142       | 18        | 9.2%            |
| Sales             | 88        | 12        | 14.1%           |
| Marketing         | 34        | 4         | 8.8%            |
| Customer Success  | 52        | 6         | 11.5%           |
| Finance & Legal   | 22        | 2         | 4.5%            |
| HR & People Ops   | 14        | 1         | 7.1%            |
| G&A / Ops         | 18        | 3         | 5.6%            |
| Product           | 28        | 5         | 6.4%            |
| Design            | 22        | 3         | 9.1%            |
| **TOTAL**         | **420**   | **54**    | **10.0%**       |

### Recent Hiring Activity
- March 2025: 22 new hires (11 Engineering, 5 Sales, 3 CS, 2 Marketing, 1 HR)
- Q1 2025 total: 61 new hires vs 14 departures → net +47
- Average time-to-hire: 38 days (Engineering: 52 days)

### Workforce Demographics
- Gender: 48% women, 50% men, 2% non-binary/other
- Remote: 61% | Hybrid: 28% | In-office: 11%
- Regions: 68% North America, 18% Europe, 9% APAC, 5% LATAM

### Performance Review — Q4 2024 Cycle
- Completion rate: 97%
- "Exceeds Expectations": 18%  |  "Meets": 67%  |  "Below": 9%  |  "PIP": 6%
- Promotions granted: 34 (8.1% of workforce)

### Employee Satisfaction (eNPS — March 2025)
- eNPS score: +42 (up from +31 in Dec 2024)
- Top concern: Career growth paths (42% of open-text feedback)
- Top strength: Team culture & collaboration (67% positive mentions)

### Upcoming HR Initiatives
- Q2 2025: Launch of new L&D platform (LinkedIn Learning Enterprise)
- Q3 2025: Compensation benchmarking & pay equity audit
- 2025 Goal: Reduce voluntary attrition to <8% company-wide
""",

    # ── Payroll (HR + C-Level) ───────────────────────────────────────────────
    DataCategory.PAYROLL: """
## NexaCorp — Payroll Data (STRICTLY CONFIDENTIAL)

### Monthly Payroll Summary (March 2025)
| Department        | Headcount | Monthly Salaries | Benefits (25%) | Total Cost   |
|-------------------|-----------|-----------------|----------------|--------------|
| Engineering       | 142       | $2,201,000      | $550,250       | $2,751,250   |
| Sales             | 88        | $1,144,000      | $286,000       | $1,430,000   |
| Marketing         | 34        | $374,000        | $93,500        | $467,500     |
| Customer Success  | 52        | $468,000        | $117,000       | $585,000     |
| Finance & Legal   | 22        | $308,000        | $77,000        | $385,000     |
| HR & People Ops   | 14        | $168,000        | $42,000        | $210,000     |
| G&A / Ops         | 18        | $198,000        | $49,500        | $247,500     |
| Product           | 28        | $448,000        | $112,000       | $560,000     |
| Design            | 22        | $286,000        | $71,500        | $357,500     |
| **TOTAL**         | **420**   | **$5,595,000**  | **$1,398,750** | **$6,993,750** |

### Compensation Bands (Individual Contributors)
| Level  | Title Example          | Base Range         | Equity (Options) |
|--------|------------------------|--------------------|------------------|
| IC1    | Junior Engineer / SDR  | $75K – $95K        | 2,000 – 5,000    |
| IC2    | Software Engineer / AE | $100K – $130K      | 5,000 – 10,000   |
| IC3    | Senior Engineer / Sr AE| $135K – $165K      | 10,000 – 20,000  |
| IC4    | Staff Eng / Principal  | $170K – $210K      | 20,000 – 40,000  |
| IC5    | Distinguished / Fellow | $215K – $260K      | 40,000 – 80,000  |

### Management Bands
| Level | Title Example        | Base Range          |
|-------|----------------------|---------------------|
| M1    | Team Lead / Manager  | $140K – $175K       |
| M2    | Senior Manager / Dir | $180K – $220K       |
| M3    | VP                   | $225K – $290K       |
| M4    | SVP / C-Level        | $300K – $450K       |

### Payroll Costs YTD (Jan–Mar 2025)
- Total salaries paid: $16.785M
- Benefits & employer taxes: $4.196M
- Bonus & commission paid: $2.340M
- Total compensation YTD: $23.321M

### Upcoming Payroll Events
- April 15: Annual merit increase cycle effective (avg 4.5% increase budgeted)
- May 1: New benefits open enrollment begins
- Q2 2025: Sales commission plan restructuring (OTE increases ~8%)
""",

    # ── Product Roadmap (Engineering + C-Level) ──────────────────────────────
    DataCategory.PRODUCT_ROADMAP: """
## NexaCorp — Product Roadmap (CONFIDENTIAL)

### 2025 Product Themes
1. **AI-Augmented Workflows** — embed LLM intelligence into NexaFlow automations
2. **Enterprise Security & Compliance** — SOC 2 Type II, HIPAA, EU AI Act readiness
3. **Platform Openness** — accelerate NexaConnect marketplace (target: 150 integrations by EOY)
4. **Performance at Scale** — support 10M+ workflow executions/day per customer

### Q2 2025 Planned Releases
| Feature                           | Team         | Status       | Target Date |
|-----------------------------------|--------------|--------------|-------------|
| AI Step Composer (GPT-4o powered) | Platform     | In Progress  | May 15      |
| SSO via SAML 2.0 & OIDC           | Auth         | In Progress  | April 30    |
| Workflow Version History v2       | Core         | In Progress  | May 31      |
| NexaInsight: Custom Dashboards    | Analytics    | In QA        | April 25    |
| Bulk Action API v3                | API Platform | In Design    | June 30     |
| Mobile App 2.0 (iOS & Android)    | Mobile       | In Progress  | June 15     |

### Q3 2025 Planned Releases
- NexaConnect Marketplace public launch (target 80 integrations at launch)
- AI-powered anomaly detection in NexaInsight
- Multi-region data residency (EU, APAC)
- Audit log streaming to SIEM tools (Splunk, Datadog)
- Enterprise admin console redesign

### Q4 2025 / 2026 Horizon
- NexaFlow embedded iPaaS capability
- Agentic AI workflows (experimental)
- Self-hosted / private cloud deployment option
- Advanced RBAC with attribute-based access control

### Product KPIs (Q1 2025)
- Feature adoption (AI features): 34% of active customers tried ≥1 AI feature
- P0 bugs resolved avg: 4.1 hours
- Deployment frequency: 3.2x per week
- DORA lead time: 2.4 days
""",

    # ── Engineering Docs (Engineering + C-Level) ─────────────────────────────
    DataCategory.ENGINEERING_DOCS: """
## NexaCorp — Engineering Documentation (CONFIDENTIAL)

### System Architecture Overview
NexaCorp's platform is a cloud-native microservices system deployed on AWS (primary) with GCP for ML workloads.

**Core Services:**
- **workflow-engine** — Golang, Kafka-based event streaming, 99.98% uptime SLA
- **api-gateway** — Node.js/Fastify, handles 12M requests/day
- **auth-service** — Rust, JWT + OAuth 2.0, SSO integrations
- **analytics-service** — Python/FastAPI, ClickHouse for OLAP queries
- **notification-service** — Go, supports email/SMS/Slack/webhooks
- **integration-hub** — TypeScript, manages 60+ third-party connectors

**Data Layer:**
- PostgreSQL 15 (primary OLTP, multi-region RDS)
- Redis 7 (caching, rate-limiting, session storage)
- ClickHouse (analytics/reporting, 50TB+)
- S3 (object storage, workflow artifacts)
- Kafka (event streaming, 500K msgs/sec peak)

### Engineering Team Structure
- Platform Core: 28 engineers (workflow engine, API, infra)
- Product Engineering: 44 engineers (features, UI/UX frontend in React)
- Data & ML: 18 engineers (NexaInsight, AI features)
- Security & DevOps: 14 engineers (infra, CI/CD, compliance)
- Mobile: 8 engineers (iOS Swift, Android Kotlin)
- API & Integrations: 12 engineers (NexaConnect, partner APIs)
- QA Automation: 18 engineers

### On-Call & Incident Management
- PagerDuty rotation: 24/7 coverage across NA + EU timezones
- P0 (Critical): 15-min response SLA  |  P1: 1-hour  |  P2: 4-hour
- Incident post-mortems: mandatory for P0/P1 within 48 hours
- Runbooks: stored in Confluence under "Engineering > Runbooks"

### Security & Compliance
- SOC 2 Type I certified (achieved Q3 2024); Type II audit in progress (target Q2 2025)
- Annual penetration testing by CrowdStrike (last: October 2024, 0 critical findings)
- Bug bounty program via HackerOne (launched Jan 2025, $200K allocated)
- Data encryption: AES-256 at rest, TLS 1.3 in transit

### Engineering Velocity (Q1 2025)
- PRs merged: 1,847
- Deploys to production: 182
- Test coverage (avg): 84%
- Sprint velocity: 94% of planned story points delivered
- Tech debt sprints: 1 per 6-week cycle (15% of eng capacity)

### Key Tools & Stack
- **Version control:** GitHub Enterprise
- **CI/CD:** GitHub Actions + ArgoCD (GitOps)
- **Observability:** Datadog (APM, logs, metrics), PagerDuty
- **Project mgmt:** Linear (engineering), Jira (cross-functional)
- **Docs:** Confluence + Notion hybrid
- **Communication:** Slack (20+ engineering channels)
""",
}


def get_data_for_role(accessible_categories: list) -> str:
    """Return concatenated data for the given list of accessible DataCategory values."""
    sections = []
    for category in accessible_categories:
        if category in COMPANY_DATA:
            sections.append(COMPANY_DATA[category])
    return "\n\n---\n\n".join(sections)
