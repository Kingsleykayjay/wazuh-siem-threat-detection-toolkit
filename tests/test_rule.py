"""Offline smoke tests; not a Wazuh engine emulation."""
import json
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RuleSmokeTests(unittest.TestCase):
    def setUp(self):
        self.group = ET.parse(ROOT / "rules/local_rules.xml").getroot()
        self.rule = self.group.find("rule")

    def test_structure(self):
        self.assertEqual(self.group.tag, "group")
        self.assertEqual(self.group.get("name"), "process_monitoring,")
        self.assertEqual(len(self.group.findall("rule")), 1)
        self.assertEqual(self.rule.get("id"), "100500")
        self.assertEqual(self.rule.get("level"), "12")
        self.assertTrue(self.rule.findtext("description"))

    def test_expected_signature(self):
        self.assertEqual(self.rule.findtext("match"), "nc -lvp")

    def test_synthetic_examples(self):
        signature = self.rule.findtext("match")
        examples = json.loads((ROOT / "examples/process-events.json").read_text())
        self.assertGreaterEqual(len(examples), 5)
        for event in examples:
            with self.subTest(event=event["name"]):
                self.assertEqual(signature in event["text"], event["expected_literal_match"])


if __name__ == "__main__":
    unittest.main()
