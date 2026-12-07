#!/usr/bin/env python3
"""Regression tests for Event ID procedure mappings and public output."""

from __future__ import annotations

import copy
import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from generate_event_id_reference import (  # noqa: E402
    PROCEDURE_CATALOG,
    SNAPSHOT,
    PRODUCTS,
    SOURCE,
    applies_to_version,
    expected_files,
    navigation_include,
    public_event,
    validate_procedure_catalog,
    version_tuple,
)


class ProductVersionTests(unittest.TestCase):
    def test_release_order_including_historical_suffixes_and_numeric_patches(self):
        versions = ["18.4", "18.4a", "18.4b", "18.4.3", "18.4.4", "18.5", "26.12", "26.12.1"]
        self.assertEqual(versions, sorted(reversed(versions), key=version_tuple))
        self.assertLess(version_tuple("26.9"), version_tuple("26.10"))
        self.assertLess(version_tuple("26.12.2"), version_tuple("26.12.10"))
        self.assertEqual(version_tuple("18.4A"), version_tuple("18.4a"))
        self.assertEqual(version_tuple("26.12"), version_tuple("26.12.0"))

    def test_introduced_version_controls_event_inclusion(self):
        event = {"introduced_in": {"winsyslog": "18.4b"}}
        self.assertFalse(applies_to_version(event, "winsyslog", "18.4a"))
        self.assertTrue(applies_to_version(event, "winsyslog", "18.4b"))
        self.assertTrue(applies_to_version(event, "winsyslog", "18.4.3"))
        event["introduced_in"]["winsyslog"] = "26.12.1"
        self.assertFalse(applies_to_version(event, "winsyslog", "26.12"))
        self.assertTrue(applies_to_version(event, "winsyslog", "26.12.1"))
        self.assertTrue(applies_to_version(event, "eventreporter", "26.12"))

    def test_rejects_malformed_versions(self):
        for value in ("", "v26.12", "26..12", "26.12-rc1", "26.12 "):
            with self.subTest(value=value), self.assertRaises(ValueError):
                version_tuple(value)


class EventIdProcedureTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
        self.procedures = json.loads(PROCEDURE_CATALOG.read_text(encoding="utf-8"))

    def test_generated_pages_respect_patch_introduction(self):
        event = next(item for item in self.catalog["events"] if "winsyslog" in item["products"])
        event["introduced_in"]["winsyslog"] = "26.12.1"
        path = SOURCE / "winsyslogspecific" / "event-id-reference" / f"event-id-{event['event_id']}.rst"
        with patch("generate_event_id_reference.conf_value", return_value="26.12"):
            self.assertNotIn(path, expected_files(self.catalog, self.procedures, SOURCE))
        with patch("generate_event_id_reference.conf_value", return_value="26.12.1"):
            self.assertIn(path, expected_files(self.catalog, self.procedures, SOURCE))

    def test_current_registry_is_complete(self):
        self.assertEqual([], validate_procedure_catalog(self.catalog, self.procedures))

    def test_missing_mapping_fails(self):
        procedures = copy.deepcopy(self.procedures)
        del procedures["event_mappings"][self.catalog["events"][0]["id"]]
        self.assertTrue(any("missing procedure mapping" in item for item in validate_procedure_catalog(self.catalog, procedures)))

    def test_ready_registry_rejects_draft_content(self):
        procedures = copy.deepcopy(self.procedures)
        procedures["catalog_status"] = "ready"
        next(iter(procedures["procedures"].values()))["review_status"] = "draft"
        next(iter(procedures["event_mappings"].values()))["review_status"] = "draft"
        errors = validate_procedure_catalog(self.catalog, procedures)
        self.assertTrue(any("unreviewed procedure" in item for item in errors))
        self.assertTrue(any("unreviewed mapping" in item for item in errors))

    def test_wrong_product_mapping_fails(self):
        procedures = copy.deepcopy(self.procedures)
        event = self.catalog["events"][0]
        mapping = procedures["event_mappings"][event["id"]]
        for procedure_id in mapping["procedure_ids"]:
            procedures["procedures"][procedure_id]["products"] = []
        errors = validate_procedure_catalog(self.catalog, procedures)
        self.assertTrue(any("no mapped procedure applies" in item for item in errors))

    def test_public_event_omits_internal_join_fields(self):
        event = self.catalog["events"][0]
        mapping = self.procedures["event_mappings"][event["id"]]
        key = event["products"][0]
        product = {
            **PRODUCTS[key],
            "key": key,
            "baseurl": "https://example.invalid/manual/",
            "procedure_by_id": self.procedures["procedures"],
            "event_by_id": {item["id"]: item for item in self.catalog["events"] if key in item["products"]},
        }
        exported = public_event(event, product, mapping)
        self.assertFalse({"id", "kind", "products", "event_sources", "related_ids"} & set(exported))
        self.assertTrue(exported["procedures"])

    def test_product_procedure_uses_sphinx_event_links(self):
        files = expected_files(self.catalog, self.procedures, SOURCE)
        path = (
            SOURCE
            / "winsyslogspecific"
            / "event-id-reference"
            / "procedure"
            / "snmp-verify-trap-path.rst"
        )
        page = files[path]
        self.assertIn(
            ":ref:`WinSyslog Event ID 11016 <winsyslog-event-id-11016>`",
            page,
        )
        self.assertNotIn("- WinSyslog Event ID 11016", page)
        self.assertNotIn(
            SOURCE / "shared" / "troubleshooting" / "event-id" / "snmp-verify-trap-path.rst",
            files,
        )

    def test_draft_navigation_is_available_only_to_preview_builds(self):
        catalog = copy.deepcopy(self.catalog)
        procedures = copy.deepcopy(self.procedures)
        catalog["catalog_status"] = "draft"
        procedures["catalog_status"] = "draft"
        self.assertNotIn("event-id-reference/index", navigation_include(catalog, procedures))
        with patch.dict(os.environ, {"EVENT_ID_REFERENCE_PREVIEW": "1"}):
            self.assertIn("event-id-reference/index", navigation_include(catalog, procedures))

    def test_ready_navigation_is_published_without_preview_override(self):
        self.assertIn("event-id-reference/index", navigation_include(self.catalog, self.procedures))


if __name__ == "__main__":
    unittest.main()
