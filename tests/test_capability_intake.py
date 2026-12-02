"""Contracts for upstream capability intake and shared command conventions."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CapabilityIntakeTests(unittest.TestCase):
    def read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_all_entry_points_distinguish_inventory_and_authorized_work(self):
        for name in ["product-init-elicitor", "product-change-standardizer",
                     "generate-feature-list", "sync-feature-list", "execute-next-feature"]:
            native = self.read(f"claude-code/skills/{name}/SKILL.md")
            portable = self.read(f"ai-agnostic-prompts/{name}.prompt.md")
            heading = re.search(r"^# .+$", native, re.M).group()
            body = native[native.index(heading):]
            match = re.search(r"^" + re.escape(heading) + r"$", portable, re.M)
            with self.subTest(workflow=name):
                self.assertIsNotNone(match)
                self.assertEqual(body, portable[match.start():])
                self.assertIn("docs/function-list.md", body)
                self.assertIn("blanket authorization", body)

    def test_scope_changes_and_legacy_adoption_are_bounded(self):
        text = self.read("methodology/07-document-boundaries.md")
        for invariant in ["before updating Product", "boundaries update Product directly",
                          "only the currently authorized scope", "not detailed acceptance",
                          "never silently let a broad item override", "business Feature sources",
                          "mark it as partial", "absence does not block already-planned execution"]:
            self.assertIn(invariant, text)
        sync = self.read("claude-code/skills/sync-feature-list/SKILL.md")
        self.assertIn("do not create, obsolete or revise a Feature from an inventory-only edit", sync)
        self.assertIn("technical task sourced to design/rules", sync)

    def test_bootstrap_defers_planning_only_until_rules_exist(self):
        bootstrap = self.read("BOOTSTRAP.md")
        standardizer = self.read("claude-code/skills/product-change-standardizer/SKILL.md")
        for text in [bootstrap, standardizer]:
            self.assertIn("defer_feature_planning_until_rules: true", text)
            self.assertIn("Feature planning pending: Bootstrap STEP 3", text)
        for invariant in ["before invoking any planning workflow",
                          "before execution can begin", "never a successful synchronization",
                          "Outside this explicit Bootstrap context",
                          "instead of offering implementation",
                          "only the explicit Bootstrap deferral"]:
            self.assertIn(invariant, standardizer)
        self.assertIn("## Scope notes", self.read("examples/greenfield-todo-app/docs/function-list.md"))

    def test_full_intake_contract_does_not_drift_between_entry_points(self):
        canonical = self.read("methodology/07-document-boundaries.md")
        contract = canonical[canonical.index("## Capability inventory before Product"):].strip()
        for path in ["BOOTSTRAP.md", "methodology/templates/coding_rules.md.tmpl",
                     "claude-code/skills/product-change-standardizer/SKILL.md"]:
            with self.subTest(path=path):
                self.assertIn(contract, self.read(path))

    def test_command_defaults_match_with_scoped_exceptions(self):
        for path in ["methodology/templates/coding_rules.md.tmpl",
                     "coding-rules-library/engines/backend-service.md",
                     "coding-rules-library/engines/web-frontend.md"]:
            text = self.read(path)
            with self.subTest(path=path):
                self.assertIn("executor-noun", text)
                self.assertIn("RenderJobSubmitter", text)
                self.assertIn("do()", text)
                self.assertIn("per file", text)
                self.assertNotRegex(text, r"`do`, `run`.*`execute`")
        backend = self.read("coding-rules-library/engines/backend-service.md")
        self.assertIn("must not access persistence models directly", backend)
        self.assertIn("must not commit independently", backend)
        self.assertIn("must separate views -> logic -> models", backend)
        self.assertIn("migration is authorized", backend)
        frontend = self.read("coding-rules-library/engines/web-frontend.md")
        self.assertIn("Do not wrap every click in a class", frontend)

    def test_template_and_upgrade_do_not_reset_project_state(self):
        template = self.read("methodology/templates/function-list.md.tmpl")
        self.assertIn("not an implementation-status report", template)
        self.assertIn("partial inventory", template)
        for path in ["BOOTSTRAP.md", "upgrade-notes.md"]:
            text = self.read(path)
            self.assertIn("docs/function-list.md", text)
            self.assertIn("existing", text.lower())
            self.assertIn("do()", text)
        upgrade = self.read("upgrade-notes.md")
        self.assertIn("preserve acceptance_mode", upgrade)
        self.assertIn("without retrospective history rewrites or plan regeneration", upgrade)


if __name__ == "__main__":
    unittest.main()
