"""Regression contracts for automated delivery and its safety boundaries."""
import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


class AutomatedDeliveryTests(unittest.TestCase):
    def read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_canonical_execution_matches_both_distribution_bodies(self):
        paths = ["methodology/03-execute-loop.md",
                 "claude-code/skills/execute-next-feature/SKILL.md",
                 "ai-agnostic-prompts/execute-next-feature.prompt.md"]
        bodies = [self.read(path).split("This is a mandatory", 1)[1] for path in paths]
        self.assertEqual(bodies[0], bodies[1])
        self.assertEqual(bodies[0], bodies[2])

    def test_automatic_start_and_resume_do_not_reset_or_expand_authorization(self):
        text = self.read("methodology/03-execute-loop.md")
        for contract in ["resume it by default", "no additional start-work approval",
                         "do not reset or archive active work", "original start baseline",
                         "Never commit, stash, or restore unrelated work without authorization",
                         "A false setting does not authorize new scope"]:
            self.assertIn(contract, text)
        self.assertNotIn("Do not modify implementation files before approval", text)

    def test_acceptance_keeps_core_and_manual_requirements(self):
        text = self.read("methodology/03-execute-loop.md")
        for contract in ["explicit human verification result for inherently non-automatable judgment",
                         "Core behavior cannot be deferred", "explicitly user-approved non-core deferral",
                         "Reject an unknown mode", "follow its current rules until migration is authorized",
                         "wait for explicit acceptance before Stage 6",
                         "main implementation context must never substitute"]:
            self.assertIn(contract, text)
        self.assertNotIn("Automated evidence never replaces human acceptance", text)

    def test_mixed_batch_final_baseline_and_deferral_survive_documentation_tail(self):
        text = self.read("methodology/03-execute-loop.md")
        for contract in ["A single Feature is one batch", "final code of the authorized implementation batch",
                         "even when the last Feature is documentation-only", "unless explicitly deferred",
                         "Only an explicit user instruction may defer", "catch-up timing",
                         "final batch suite must cover the final implementation baseline",
                         "`done` does not imply a pending full suite passed"]:
            self.assertIn(contract, text)
        progress = self.read("methodology/templates/progress.md.tmpl")
        self.assertIn("never archive away an unexecuted full suite", progress)

    def test_editorial_exception_does_not_authorize_substantive_changes(self):
        text = self.read("claude-code/skills/sync-feature-list/SKILL.md")
        for contract in ["Stage 3 establishes authorization", "recorded editorial-only authorization",
                         "does not cover substantive changes", "missing-anchor migration gate",
                         "Large relocation diffs alone do not require regeneration"]:
            self.assertIn(contract, text)
        self.assertNotIn("Never enter Stage 4 without explicit confirmation.\n", text)
        generation = self.read("claude-code/skills/generate-feature-list/SKILL.md")
        self.assertIn("explicitly authorized technical tasks justified by design or rules", generation)
        standardizer = self.read("claude-code/skills/product-change-standardizer/SKILL.md")
        self.assertIn("only when no Feature plan exists or the user explicitly requests complete replacement", standardizer)

    def test_bootstrap_defaults_preserve_existing_policy_and_example_separates_suites(self):
        bootstrap = self.read("BOOTSTRAP.md")
        self.assertIn("illustrates a NEW project only", bootstrap)
        self.assertIn("keep its explicit `acceptance_mode`", bootstrap)
        self.assertIn("do not fill new automated defaults merely to match this example", bootstrap)
        config = json.loads(self.read("examples/greenfield-todo-app/docs/methodology-config.json"))
        self.assertEqual(config["acceptance_mode"], "automated-tests")
        self.assertEqual(config["static_check_cmd"], "npm run typecheck")
        self.assertEqual(config["test_cmd"], "npm test")
        self.assertTrue(config["pause_after_each_feature"])

    def test_backend_and_frontend_defaults_preserve_operation_boundaries(self):
        backend = self.read("coding-rules-library/engines/backend-service.md")
        for contract in ["views -> logic -> models", "one top-level business command",
                         "must not access persistence models directly", "must not commit independently",
                         "Pure calculations and trivial stateless utilities remain functions"]:
            self.assertIn(contract, backend)
        frontend = self.read("coding-rules-library/engines/web-frontend.md")
        for contract in ["Multi-step actions", "Do not wrap every click in a class",
                         "Server rules and authorization remain authoritative on the server",
                         "do not share mutable intermediate state", "cancellation and stale-result handling"]:
            self.assertIn(contract, frontend)

    def test_new_document_links_and_public_completion_gates_are_consistent(self):
        for name in ["README.md", "README.zh-CN.md", "BOOTSTRAP.md", "upgrade-notes.md",
                     "methodology/07-document-boundaries.md", "methodology/04-coding-rules-4-layers.md"]:
            content = self.read(name)
            for raw in re.findall(r"\[[^\]]+\]\(([^)]+)\)", content):
                if raw.startswith(("http:", "https:", "mailto:", "#")):
                    continue
                target = unquote(raw.split("#", 1)[0])
                with self.subTest(source=name, target=target):
                    self.assertTrue((ROOT / name).parent.joinpath(target).resolve().exists())
        self.assertNotIn("An AI must never mark a Feature Done by itself", self.read("README.md"))
        self.assertNotIn("AI 不能自行把 Feature 标记为 Done", self.read("README.zh-CN.md"))


if __name__ == "__main__":
    unittest.main()
