import os
import json


# Swap this constant for a real Anthropic API call once the UI is validated.
PLACEHOLDER_RESULT = {
    "overall_score": 74,
    "headline": "Strong product and data background with measurable delivery track record, but missing the technical depth in ML infrastructure and distributed systems this role requires.",
    "strong_matches": [
        {
            "jd_requirement": "5+ years leading cross-functional product initiatives",
            "resume_evidence": "Led 4 product launches coordinating eng, design, legal, and marketing at Series B fintech",
            "strength": "Direct experience at the same scale and cross-functional complexity the role describes"
        },
        {
            "jd_requirement": "Proficiency in SQL and data analysis",
            "resume_evidence": "Used SQL daily for funnel analysis and retention cohorts; built dashboards in Looker",
            "strength": "Practical, production-level use rather than academic — matches the JD's emphasis on self-serve analysis"
        },
        {
            "jd_requirement": "Experience defining APIs and working closely with engineering",
            "resume_evidence": "Authored 12 API contracts reviewed and shipped by backend team; embedded in two-week sprints",
            "strength": "Rare PM-level technical depth; directly matches the JD's 'technical PM' framing"
        },
        {
            "jd_requirement": "Track record of shipping 0-to-1 products",
            "resume_evidence": "Launched two net-new products from ideation to GA within 9 months each",
            "strength": "Both launches are in the same domain (B2B SaaS) as the target company"
        },
        {
            "jd_requirement": "Comfort with ambiguous, fast-moving environments",
            "resume_evidence": "Three roles at companies with under 100 employees during hypergrowth phases",
            "strength": "Repeated exposure, not a one-off — signals genuine adaptability"
        }
    ],
    "gaps": [
        {
            "jd_requirement": "Experience with ML model deployment or ML-adjacent product work",
            "severity": "high",
            "mitigation": "Surface any experimentation frameworks you've used (A/B, feature flags) and any work alongside data science teams — frame proximity to ML as context for scoping features"
        },
        {
            "jd_requirement": "Familiarity with distributed systems concepts (queues, eventual consistency)",
            "severity": "medium",
            "mitigation": "If you've shipped features touching async workflows or event-driven pipelines, name them explicitly in your resume"
        },
        {
            "jd_requirement": "Enterprise sales cycle experience (12+ month deals)",
            "severity": "medium",
            "mitigation": "Highlight any work with procurement, legal review, or enterprise pilot programs — even partial exposure counts"
        },
        {
            "jd_requirement": "Prior startup founding or early-stage (seed/pre-seed) experience",
            "severity": "low",
            "mitigation": "Not a blocker — emphasize the 0-to-1 launches and the autonomy you held in those roles"
        }
    ],
    "hidden_strengths": [
        {
            "implicit_competency": "Regulatory and compliance reasoning",
            "evidence_in_resume": "Coordinated legal review for two fintech product launches involving PCI-DSS scope decisions",
            "why_implicit": "Listed as a project detail rather than a skill — buried in a bullet under a launch",
            "matches_jd_requirement": "Must navigate compliance constraints in a regulated industry",
            "rewrite_suggestion": "Add to skills or summary: 'Shipping in regulated environments (PCI-DSS, SOC 2-adjacent workflows)'"
        },
        {
            "implicit_competency": "Pricing strategy and monetization design",
            "evidence_in_resume": "Restructured freemium tier that increased paid conversion by 18% — mentioned in one bullet",
            "why_implicit": "The outcome is quantified but the strategic skill (pricing model design) is not named",
            "matches_jd_requirement": "Own pricing and packaging decisions for new product lines",
            "rewrite_suggestion": "Add a dedicated bullet: 'Redesigned freemium-to-paid conversion model, increasing paid conversion 18% — included seat-based vs usage-based pricing analysis'"
        },
        {
            "implicit_competency": "Internal tooling and developer experience sensibility",
            "evidence_in_resume": "Built internal Notion-based spec templates adopted by 3 other PMs on the team",
            "why_implicit": "Framed as process work, not a product skill — but it signals systems thinking and empathy for tooling users",
            "matches_jd_requirement": "Will own developer-facing product surface",
            "rewrite_suggestion": "Reframe as: 'Designed PM spec workflow adopted team-wide — applied the same user-empathy lens to internal tooling as to customer products'"
        },
        {
            "implicit_competency": "Vendor and partner negotiation",
            "evidence_in_resume": "Selected and onboarded two third-party data providers; managed contract terms",
            "why_implicit": "Treated as logistics in the resume, but it signals business development and make-vs-buy judgment",
            "matches_jd_requirement": "Evaluate and manage third-party integrations and partnerships",
            "rewrite_suggestion": "Add: 'Led vendor selection and contract negotiation for two data provider partnerships — including SLA, pricing, and exit clause terms'"
        },
        {
            "implicit_competency": "Stakeholder communication under pressure",
            "evidence_in_resume": "Presented roadmap to board twice during pivots; managed expectations across 6 departments",
            "why_implicit": "The fact of presenting is listed, not the skill of managing conflicting stakeholder priorities under scrutiny",
            "matches_jd_requirement": "Regular executive and board-level communication expected",
            "rewrite_suggestion": "Reframe: 'Presented product strategy to board during two company pivots, synthesizing conflicting input from 6 stakeholders into a single prioritized roadmap'"
        }
    ],
    "bullet_rewrites": [
        {
            "original": "Worked on improving the onboarding experience for new users.",
            "rewritten": "Redesigned new user onboarding flow, reducing time-to-first-value from 14 days to 6 and increasing 30-day retention by 22%.",
            "changes_made": [
                "Replaced vague verb 'worked on' with outcome-driven 'redesigned'",
                "Quantified both the input change (time) and the business outcome (retention)",
                "Removed passive construction"
            ],
            "tied_to_jd": "Owns activation and retention metrics for the core product"
        },
        {
            "original": "Managed relationships with external partners and vendors.",
            "rewritten": "Negotiated and managed contracts with 3 data infrastructure vendors, cutting annual costs by $180K while maintaining 99.5% SLA uptime.",
            "changes_made": [
                "Specified what kind of relationships (vendor contracts)",
                "Added a concrete cost outcome",
                "Added a quality constraint (SLA) to show tradeoff awareness"
            ],
            "tied_to_jd": "Evaluate and manage third-party integrations and partnerships"
        },
        {
            "original": "Collaborated with engineering to ship new features on time.",
            "rewritten": "Partnered with a 6-engineer team to deliver 4 API-first features in Q3, maintaining 100% sprint commitment across an 8-week release cycle.",
            "changes_made": [
                "Replaced 'collaborated' with specific team size and delivery scope",
                "Named the technical surface (API-first) relevant to this JD",
                "Converted 'on time' into a measurable delivery record"
            ],
            "tied_to_jd": "Technical PM who can define APIs and drive engineering execution"
        }
    ]
}


def analyze(resume: str, jd: str) -> dict:
    """Return analysis of resume vs job description. Currently returns placeholder data."""
    return PLACEHOLDER_RESULT
