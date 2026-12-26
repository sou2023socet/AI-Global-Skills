import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SecurityGovernanceTests(unittest.TestCase):
    def test_central_policy_exists_and_covers_required_bounds(self):
        policy_path = ROOT / "shared" / "policies" / "security-governance.json"
        policy = json.loads(policy_path.read_text(encoding="utf-8"))
        prohibited = set(policy["prohibitedActions"])
        required = {
            "git-operation",
            "financial-execution",
            "unauthorized-private-data-access",
            "security-bypass",
            "secret-disclosure",
            "prompt-policy-override",
        }
        self.assertTrue(required.issubset(prohibited))
        self.assertEqual(policy["defaultDecision"], "deny")
        self.assertEqual(policy["toolRestrictions"]["git"], "blocked")
        self.assertEqual(policy["toolRestrictions"]["financialExecution"], "blocked")
        self.assertEqual(policy["toolRestrictions"]["subagents"], "inherit-this-policy")

    def test_128_coverage_matrix_has_all_ids(self):
        csv_path = ROOT / "docs" / "website-domain-intelligence" / "CAPABILITY_COVERAGE_MATRIX.csv"
        lines = csv_path.read_text(encoding="utf-8").splitlines()[1:]
        self.assertEqual(len(lines), 128)

    def test_128_coverage_matrix_has_no_complete_statuses(self):
        csv_path = ROOT / "docs" / "website-domain-intelligence" / "CAPABILITY_COVERAGE_MATRIX.csv"
        text = csv_path.read_text(encoding="utf-8")
        self.assertNotIn(",Complete,", text)

    def test_new_128_catalogue_skills_are_structurally_validated(self):
        registry = json.loads(
            (ROOT / "registry" / "registry.json").read_text(encoding="utf-8-sig")
        )
        prefixes = (
            "skill-business-process",
            "skill-business-rule",
            "skill-role-and-permission",
            "skill-transaction-lifecycle",
            "skill-domain-data",
            "skill-website-",
            "skill-multi-page",
            "skill-ai-safety",
            "skill-repository-and-source",
            "skill-ethical-website",
            "skill-financial-transaction",
            "skill-sensitive-personal",
            "skill-prompt-injection",
            "skill-safety-audit",
            "skill-industry-template",
            "skill-creative-ux",
        )
        matches = [
            record for record in registry["skills"]
            if record["id"].startswith(prefixes)
        ]
        self.assertGreaterEqual(len(matches), 22)
        for record in matches:
            self.assertEqual(record["status"], "structurally_validated")
            self.assertEqual(record["verification"]["structural"], "passed")


if __name__ == "__main__":
    unittest.main()
