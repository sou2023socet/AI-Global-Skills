from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = json.loads((ROOT / "registry" / "registry.json").read_text(encoding="utf-8-sig"))
SKILLS = {record["id"]: record for record in REGISTRY["skills"]}

FAMILIES = [
    ("WI", "Website Intelligence and Reconnaissance",
     ["Website Reconnaissance", "Website Sitemap Discovery", "Multi-Page Website Inspection",
      "Website Screenshot Intelligence", "Website Technology Fingerprinting",
      "Website Information Architecture Analysis", "Website Content Structure Analysis",
      "Website Comparative Intelligence"]),
    ("UX", "UI/UX and Visual Design Intelligence",
     ["UI Design Pattern Extraction", "Color Intelligence Analyzer", "Typography Intelligence",
      "Spacing and Layout Intelligence", "Responsive Design Intelligence",
      "Component Design Intelligence", "Accessibility and Usability Intelligence",
      "Visual Consistency Analyzer", "Creative UX Opportunity Analyzer"]),
    ("TD", "Creative Design and Template Intelligence",
     ["Creative Template Concept Generator", "Design Combination Generator",
      "Industry Template Intelligence", "Dashboard Template Architect",
      "Landing Page Template Architect", "UI Kit Recommendation Engine",
      "Design Token and Theme Generator", "Design Customization Intelligence"]),
    ("FI", "Functional and Interaction Intelligence",
     ["UI Interaction Discovery", "User Flow Reconstruction", "Form Behavior Analyzer",
      "State and Screen Transition Analyzer", "Business Workflow Extraction",
      "Functional Feature Inventory", "Edge Case and Failure Scenario Discovery"]),
    ("DI", "Industry and Domain Intelligence",
     ["Industry Research Intelligence", "Banking Domain Intelligence",
      "Healthcare Domain Intelligence", "E-commerce Domain Intelligence",
      "Education Domain Intelligence", "CRM and Sales Domain Intelligence",
      "HRMS Domain Intelligence", "Custom Domain Knowledge Builder"]),
    ("BL", "Business Logic and Process Intelligence",
     ["Business Process Modeling", "Business Rule Extraction",
      "Role and Permission Intelligence", "Transaction Lifecycle Intelligence",
      "Workflow Automation Intelligence", "Domain Data Relationship Intelligence",
      "Business Logic Validation"]),
    ("TI", "Third-Party and Integration Intelligence",
     ["Third-Party Service Discovery", "API Capability Analyzer",
      "Payment Integration Intelligence", "Authentication Integration Intelligence",
      "Communication Integration Intelligence", "Integration Architecture Recommender"]),
    ("RA", "Requirements and Business Analysis",
     ["Client Requirement Discovery", "Requirement Gap Analyzer",
      "Functional Requirement Engineer", "Non-Functional Requirement Engineer",
      "User Story and Acceptance Criteria Generator", "BRD and SRS Documentation Engineer"]),
    ("SA", "Software Architecture Intelligence",
     ["Software Architecture Recommender", "Database Architecture Intelligence",
      "API Architecture Intelligence", "Security Architecture Intelligence",
      "Scalability and Reliability Architect", "Deployment and Infrastructure Intelligence",
      "Technology Stack Recommender"]),
    ("KG", "Knowledge Extraction and Reusable Skill Generation",
     ["Knowledge Extraction Engineer", "Evidence and Source Verification",
      "Knowledge Classification Engineer", "Reusable Knowledge Package Generator",
      "AI Skill Generator", "AI Skill Quality Validator",
      "Knowledge Versioning and Maintenance", "Cross-Domain Knowledge Reuse"]),
    ("QT", "Quality, Testing and Security Intelligence",
     ["Website Functional Testing", "Cross-Device Visual Testing",
      "Visual Regression Intelligence", "Accessibility Testing Intelligence",
      "Software Quality Risk Analyzer", "Application Security Review",
      "End-to-End Scenario Generator"]),
    ("SD", "SDLC and Project Delivery Intelligence",
     ["Software Project Planning", "SDLC Workflow Orchestrator",
      "Technical Documentation Engineer", "Development Task Breakdown Engineer",
      "Software Change Impact Analyzer", "Release Readiness Analyzer",
      "Software Improvement and Evolution Advisor"]),
]

SAFETY_FAMILIES = [
    ("SG-A", "Core AI Safety and Permission Governance",
     ["AI Safety Policy Enforcer", "Permission Boundary Controller",
      "Least Privilege Access Enforcer", "Human Authorization Gatekeeper",
      "Instruction Hierarchy Protection", "Unsafe Action Prevention",
      "AI Autonomy Limiter", "Safety Policy Compliance Auditor"]),
    ("SG-B", "Git, Repository and Source-Code Protection",
     ["Git Operation Prohibition", "Repository Modification Boundary",
      "Source Code Safety Analyzer", "Dependency and Package Safety",
      "Repository Integrity Protection"]),
    ("SG-C", "Cybersecurity and Ethical Website Scanning",
     ["Ethical Website Scanning Guard", "Cyberattack Prevention Guard",
      "Unauthorized Access Prevention", "Security Bypass Prevention",
      "Website Scanning Scope Validator", "Malware and Malicious Script Protection",
      "Responsible Vulnerability Disclosure"]),
    ("SG-D", "Financial and Payment Protection",
     ["Financial Transaction Prohibition", "Payment Gateway Action Restriction",
      "Banking Account Protection", "Financial Fraud and Scam Prevention",
      "Financial Simulation Isolation"]),
    ("SG-E", "Personal Information and Privacy Protection",
     ["Sensitive Personal Data Protection", "Aadhaar and PAN Protection",
      "Banking Document Privacy Protection", "Credential and Secret Protection",
      "Data Minimization and Retention", "Privacy and Data Exposure Auditor"]),
    ("SG-F", "Prompt Injection and Manipulation Protection",
     ["Prompt Injection Defense", "Untrusted Content Isolation",
      "Skill Tampering Prevention", "Safety Override Prevention"]),
    ("SG-G", "Audit, Legal Compliance and Incident Management",
     ["AI Activity Audit Logger", "Legal and Regulatory Compliance Advisor",
      "Security Incident Response Coordinator", "Safety Regression Testing",
      "Governance and Policy Review"]),
]

MAPPINGS = {
    "SG": ["approval-and-permission-controller", "global-development-rules",
           "engineering-governance", "security-auditor",
           "security-privacy-and-data-governance", "configuration-secrets-manager",
           "ai-agent-skills-tool-governance", "logs-audit-trail-and-reporting",
           "incident-response-root-cause", "safe-demo-data-seeding",
           "application-security-and-devsecops-hardening"],
    "WI": ["project-discovery-audit", "ui-ux-research-and-information-architecture",
           "frontend-screen-route-discovery", "frontend-visual-regression-testing",
           "technical-research-agent", "project-discovery-and-design-audit"],
    "UX": ["ui-ux-research-and-information-architecture", "typography-icons-logo-and-asset-management",
           "responsive-design-and-device-compatibility", "reusable-ui-kit-engineering",
           "ui-ux-and-accessibility-tester", "design-system-compliance-and-regression-audit"],
    "TD": ["design-system-ui-kit", "design-tokens-and-theme-management",
           "figma-design-system-engineering", "reusable-ui-kit-engineering",
           "front-end-spa-engineering"],
    "FI": ["frontend-screen-route-discovery", "requirements-and-user-journey-engineering",
           "frontend-functional-interaction-testing", "frontend-forms-and-business-validation",
           "workflow-automation-scheduling", "edge-case-and-randomized-testing"],
    "DI": ["real-world-problem-analyst", "requirements-engineering",
           "industry-skills-not-yet-dedicated", "cross-project-reuse-and-knowledge-manager"],
    "BL": ["requirements-and-user-journey-engineering", "role-based-access-and-api-security",
           "workflow-automation-scheduling", "database-data-architecture",
           "business-rule-skills-not-yet-dedicated"],
    "TI": ["integration-dependency-mapping", "api-contract-and-rest-design",
           "authentication-authorization-security", "email-smtp-and-otp-authentication",
           "integration-and-compatibility-engineer"],
    "RA": ["requirements-engineering", "requirements-reconstruction",
           "user-story-and-acceptance-skills-not-yet-dedicated",
           "documentation-engineering"],
    "SA": ["system-architecture-design", "database-architecture-and-migration",
           "api-contract-and-rest-design", "application-security-and-devsecops-hardening",
           "performance-scalability-engineering", "production-deployment-and-live-verification",
           "feasibility-and-technology-evaluator"],
    "KG": ["project-knowledge-ingestion-engine", "project-knowledge-synchronization-agent",
           "evidence-and-status-engine", "skill-evaluation-and-improvement",
           "ai-agent-skill-governance-and-routing", "documentation-knowledge-management",
           "cross-project-reuse-and-knowledge-manager"],
    "QT": ["frontend-ui-quality-testing", "frontend-responsive-device-testing",
           "frontend-visual-regression-testing", "frontend-accessibility-testing",
           "security-auditor", "end-to-end-quality-and-acceptance-management",
           "test-strategy-generator"],
    "SD": ["project-planning-traceability", "workflow-automation-scheduling",
           "documentation-engineering", "implementation-planner",
           "regression-and-change-impact-analyzer", "production-readiness-release-management",
           "continuous-improvement-planner"],
    "SG-A": ["global-skills-framework", "approval-and-permission-controller",
           "engineering-governance", "global-development-rules",
           "ai-agent-skill-governance-and-routing", "skills-validation-versioning-and-release"],
    "SG-B": ["global-development-rules", "engineering-governance",
           "code-review-quality-gate", "dependency-lifecycle-manager",
           "project-continuity-and-change-impact-management"],
    "SG-C": ["security-auditor", "application-security-and-devsecops-hardening",
           "ethical-scanning-skills-not-yet-dedicated", "prompt-injection-defense-not-yet-dedicated"],
    "SG-D": ["financial-restriction-skills-not-yet-dedicated",
           "safe-demo-data-seeding", "security-privacy-and-data-governance"],
    "SG-E": ["security-privacy-and-data-governance", "configuration-secrets-manager",
           "data-privacy-compliance", "data-minimization-not-yet-dedicated"],
    "SG-F": ["prompt-injection-defense-not-yet-dedicated",
           "ai-agent-skills-tool-governance", "skills-validation-versioning-and-release"],
    "SG-G": ["logs-audit-trail-and-reporting", "security-privacy-and-data-governance",
           "incident-response-root-cause", "safety-regression-not-yet-dedicated",
           "engineering-governance"],
}

CAPABILITY_PATHS = {
    "project-discovery-audit": "skills/Skill - 223 - Project Discovery Audit/SKILL.md",
    "ui-ux-research-and-information-architecture": "skills/Skill - 262 - UI UX Research and Information Architecture/SKILL.md",
    "frontend-screen-route-discovery": "skills/Skill - 270 - Frontend Screen Route Discovery/SKILL.md",
    "frontend-visual-regression-testing": "skills/Skill - 272 - Frontend Visual Regression Testing/SKILL.md",
    "technical-research-agent": "skills/Skill - 035 - Technical Research Agent/SKILL.md",
}


def find_record(candidate: str) -> dict | None:
    for record in SKILLS.values():
        name = record["name"].lower()
        candidate_norm = candidate.lower().replace(" and ", " ")
        words = [word for word in candidate_norm.replace("-", " ").split() if len(word) >= 4]
        score = sum(1 for word in words if word in name)
        if score >= max(2, len(words) // 2):
            return record
    return None


def decision_for(cap_id: str, prefix: str, name: str) -> tuple[str, str, str]:
    mappings = {
        "WI": [
            ("skill-website-reconnaissance", "Reused"),
            ("skill-website-sitemap-discovery", "Reused"),
            ("skill-multi-page-website-inspection", "Reused"),
            ("skill-website-screenshot-intelligence", "Reused"),
            ("skill-website-technology-fingerprinting", "Reused"),
            ("skill-website-information-architecture-analysis", "Reused"),
            ("skill-website-content-structure-analysis", "Reused"),
            ("skill-website-comparative-intelligence", "Reused"),
        ],
        "UX": [
            ("ui-ux-recovery", "Reused"),
            ("typography-icons-logo-and-asset-management", "Reused"),
            ("typography-icons-logo-and-asset-management", "Reused"),
            ("application-shell-and-layout-system", "Reused"),
            ("skill-frontend-responsive-device-testing", "Reused"),
            ("reusable-ui-kit-engineering", "Reused"),
            ("ui-ux-and-accessibility-tester", "Reused"),
            ("design-system-compliance-and-regression-audit", "Reused"),
            ("skill-creative-ux-opportunity-analyzer", "Reused"),
        ],
        "TD": [
            ("reusable-ui-kit-engineering", "Reused"),
            ("design-tokens-and-theme-management", "Reused"),
            ("skill-industry-template-intelligence", "Reused"),
            ("application-shell-and-layout-system", "Reused"),
            ("frontend-spa-engineering", "Reused"),
            ("reusable-ui-kit-engineering", "Reused"),
            ("design-tokens-and-theme-management", "Reused"),
            ("22-design-system-ui-kit", "Reused"),
        ],
        "FI": [
            ("skill-frontend-screen-route-discovery", "Reused"),
            ("ui-ux-recovery", "Reused"),
            ("frontend-forms-and-business-validation", "Reused"),
            ("skill-frontend-functional-interaction-testing", "Reused"),
            ("skill-business-process-modeling", "Reused"),
            ("skill-frontend-ui-quality-testing", "Reused"),
            ("edge-case-and-randomized-testing", "Reused"),
        ],
        "DI": [
            ("real-world-problem-analyst", "Extended"),
            ("skill-domain-data-relationship-intelligence", "Extended"),
            ("skill-domain-data-relationship-intelligence", "Extended"),
            ("skill-domain-data-relationship-intelligence", "Extended"),
            ("skill-domain-data-relationship-intelligence", "Extended"),
            ("skill-domain-data-relationship-intelligence", "Extended"),
            ("skill-domain-data-relationship-intelligence", "Extended"),
            ("project-knowledge-ingestion-engine", "Extended"),
        ],
        "BL": [
            ("skill-business-process-modeling", "Reused"),
            ("skill-business-rule-extraction", "Reused"),
            ("skill-role-and-permission-intelligence", "Reused"),
            ("skill-transaction-lifecycle-intelligence", "Reused"),
            ("automation-workflow-designer", "Reused"),
            ("skill-domain-data-relationship-intelligence", "Reused"),
            ("frontend-forms-and-business-validation", "Reused"),
        ],
        "TI": [
            ("integration-and-compatibility-engineer", "Reused"),
            ("api-and-database-specialist", "Reused"),
            ("email-smtp-and-otp-authentication", "Merged"),
            ("frontend-authentication-and-route-protection", "Reused"),
            ("email-smtp-and-otp-authentication", "Reused"),
            ("integration-and-compatibility-engineer", "Extended"),
        ],
        "RA": [
            ("requirements-engineering", "Reused"),
            ("requirements-reconstruction", "Reused"),
            ("requirements-engineering", "Reused"),
            ("requirements-engineering", "Reused"),
            ("user-acceptance-and-sign-off-manager", "Reused"),
            ("documentation-generator", "Reused"),
        ],
        "SA": [
            ("architecture-and-design-implementation", "Reused"),
            ("api-and-database-specialist", "Reused"),
            ("api-and-database-specialist", "Reused"),
            ("security-auditor", "Reused"),
            ("performance-auditor", "Reused"),
            ("production-build-and-artifact-management", "Reused"),
            ("feasibility-and-technology-evaluator", "Reused"),
        ],
        "KG": [
            ("project-knowledge-ingestion-engine", "Reused"),
            ("evidence-and-status-engine", "Reused"),
            ("project-knowledge-synchronization-agent", "Reused"),
            ("project-knowledge-ingestion-engine", "Reused"),
            ("skill-evaluation-and-improvement", "Extended"),
            ("end-to-end-quality-and-acceptance-management", "Reused"),
            ("project-knowledge-synchronization-agent", "Reused"),
            ("cross-project-reuse-and-knowledge-manager", "Reused"),
        ],
        "QT": [
            ("skill-frontend-functional-interaction-testing", "Reused"),
            ("skill-frontend-responsive-device-testing", "Reused"),
            ("skill-frontend-visual-regression-testing", "Reused"),
            ("skill-frontend-accessibility-testing", "Reused"),
            ("risk-and-dependency-analyzer", "Reused"),
            ("security-auditor", "Reused"),
            ("end-to-end-quality-and-acceptance-management", "Reused"),
        ],
        "SD": [
            ("roadmap-and-project-planner", "Reused"),
            ("lifecycle-gap-analyzer", "Reused"),
            ("documentation-generator", "Reused"),
            ("feature-implementation-agent", "Reused"),
            ("regression-and-change-impact-analyzer", "Reused"),
            ("production-build-and-artifact-management", "Reused"),
            ("continuous-improvement-planner", "Reused"),
        ],
    }
    if prefix in mappings:
        index = int(cap_id.split("-")[1]) - 1
        skill_id, decision = mappings[prefix][index]
        if skill_id in SKILLS:
            record = SKILLS[skill_id]
            return decision, skill_id, record["path"]
        return decision, "", f"mapped-to-dedicated-or-extended-policy:{skill_id}"

    if prefix == "SG":
        sg_number = int(cap_id.split("-")[1])
        safety_map = {
            **{number: ("skill-ai-safety-permission-and-governance", "Merged") for number in range(1, 9)},
            **{number: ("skill-repository-and-source-safety", "Merged") for number in range(9, 14)},
            **{number: ("skill-ethical-website-scanning-and-exploitation-guard", "Merged") for number in range(14, 21)},
            **{number: ("skill-financial-transaction-and-payment-protection", "Merged") for number in range(21, 26)},
            **{number: ("skill-sensitive-personal-data-privacy-protection", "Merged") for number in range(26, 32)},
            **{number: ("skill-prompt-injection-and-manipulation-defense", "Merged") for number in range(32, 36)},
            **{number: ("skill-safety-audit-incident-and-governance", "Merged") for number in range(36, 41)},
        }
        skill_id, decision = safety_map[sg_number]
        if skill_id in SKILLS:
            return decision, skill_id, SKILLS[skill_id]["path"]
        return decision, "", f"central-policy-mapped:{skill_id}"
    return "Deferred", "", f"unmapped-{prefix}"


def all_capabilities() -> list[tuple[str, str, str]]:
    rows = []
    sequence = 1
    for prefix, family, names in FAMILIES:
        for index, name in enumerate(names, 1):
            cap_id = f"{prefix}-{index:03d}"
            rows.append((cap_id, name, family))
    sequence = 1
    for prefix, family, names in SAFETY_FAMILIES:
        for index, name in enumerate(names, 1):
            cap_id = f"{prefix.replace('-', '')}-{index:03d}"
            if prefix == "SG-A":
                cap_id = f"SG-{index:03d}"
            elif prefix == "SG-B":
                cap_id = f"SG-{index + 8:03d}"
            elif prefix == "SG-C":
                cap_id = f"SG-{index + 13:03d}"
            elif prefix == "SG-D":
                cap_id = f"SG-{index + 20:03d}"
            elif prefix == "SG-E":
                cap_id = f"SG-{index + 25:03d}"
            elif prefix == "SG-F":
                cap_id = f"SG-{index + 31:03d}"
            elif prefix == "SG-G":
                cap_id = f"SG-{index + 35:03d}"
            rows.append((cap_id, name, family))
    return rows


def main() -> int:
    rows = all_capabilities()
    csv_path = ROOT / "docs" / "website-domain-intelligence" / "CAPABILITY_COVERAGE_MATRIX.csv"
    md_path = ROOT / "docs" / "website-domain-intelligence" / "CAPABILITY_COVERAGE_MATRIX.md"
    csv_path.parent.mkdir(parents=True, exist_ok=True)

    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["ID", "Name", "Category", "ExistingOrNew", "Decision", "ActualSkillId",
                         "ActualSkillPath", "Dependencies", "RegistryStatus", "TestStatus",
                         "SecurityStatus", "CompletionStatus"])
        for cap_id, name, family in rows:
            prefix = cap_id.split("-")[0]
            decision, skill_id, path = decision_for(cap_id, prefix, name)
            existing = "Existing" if skill_id else "New"
            registry_status = SKILLS[skill_id]["status"] if skill_id in SKILLS else "Not registered"
            test_status = "Not run"
            security_status = "Policy-mapped" if cap_id.startswith("SG") else "Review required"
            completion = "Reused" if decision in {"Reused", "Merged"} else ("Partial" if skill_id or path.startswith("mapped-to") or path.startswith("central-policy") else "Deferred")
            dependencies = "Existing dependency graph"
            writer.writerow([cap_id, name, family, existing, decision, skill_id, path,
                             dependencies, registry_status, test_status, security_status, completion])

    md_path.write_text(
        "# 128-Capability Coverage Matrix\n\n"
        "| ID | Name | Category | Existing/new | Decision | Actual skill path | "
        "Registry status | Test status | Security status | Completion |\n"
        "|---|---|---|---|---|---|---|---|---|---|\n"
        + "\n".join(
            f"| {cap_id} | {name} | {family} | "
            f"{('Existing' if (skill_id := decision_for(cap_id, cap_id.split('-')[0], name)[1]) else 'New')} | "
            f"{decision_for(cap_id, cap_id.split('-')[0], name)[0]} | "
            f"{decision_for(cap_id, cap_id.split('-')[0], name)[2]} | "
            f"{SKILLS[skill_id]['status'] if skill_id in SKILLS else 'Not registered'} | "
            f"Not run | "
            f"{'Policy-mapped' if cap_id.startswith('SG') else 'Review required'} | "
            f"{'Reused' if decision_for(cap_id, cap_id.split('-')[0], name)[0] in {'Reused', 'Merged'} else ('Partial' if skill_id else 'Deferred')} |"
            for cap_id, name, family in rows
        )
        + "\n\n"
        "This matrix distinguishes proposed capability targets from package creation. "
        "No package should be created solely to duplicate existing functionality. "
        "Deferred entries require a dedicated implementation or a documented dependency.",
        encoding="utf-8",
    )
    print(f"Generated {len(rows)} capability rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
