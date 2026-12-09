"""Invariant tests for the MCP transport skeleton.

These import the package the way a consumer does — through its installed name —
rather than by file path. That is deliberate: a test that loads a module through
``importlib.util.spec_from_file_location`` proves the module's logic and proves
nothing about whether the shipped artifact can reach it. C1 and C2 in STATUS.md
exist because that gap hid a server that could not start.
"""

import json
import unittest
from pathlib import Path

from gulf_middle_east_compliance_server import unimplemented_response

ROOT = Path(__file__).resolve().parents[1]


class PackagingInvariantTests(unittest.TestCase):
    """C1 and C2: the shipped artifact imports and runs."""

    def test_server_module_imports_from_the_installed_package(self):
        # Covers both halves of the defect this test was written for: the
        # `mcp` import path the server depends on, and the intra-package
        # import that only resolved when the working directory was `src/`.
        from gulf_middle_east_compliance_server import server

        self.assertTrue(callable(server.main))
        self.assertEqual(server.mcp.name, "gulf-middle-east-compliance-server")

    def test_declared_tools_are_registered_on_the_server(self):
        import anyio

        from gulf_middle_east_compliance_server import server

        tools = {tool.name for tool in anyio.run(server.mcp.list_tools)}
        self.assertEqual(
            tools,
            {
                "query_regional_sanctions",
                "analyze_graph_relationships",
                "retrieve_memory_context",
                "estimate_chokepoint_bypass",
                "compare_entity_records",
            },
        )


class McpContractTests(unittest.TestCase):
    """C3: no tool can return, or even express, a fabricated finding."""

    def test_unavailable_tool_is_explicitly_not_implemented(self):
        payload = json.loads(
            unimplemented_response(
                "query_regional_sanctions",
                "a current official list source",
                entity="Example LLC",
            )
        )
        self.assertEqual(payload["status"], "not_implemented")
        self.assertTrue(payload["result_is_not_a_finding"])
        self.assertTrue(payload["human_review_required"])
        self.assertEqual(payload["entity"], "Example LLC")
        self.assertNotIn("clear", json.dumps(payload).lower())
        self.assertNotIn("approved", json.dumps(payload).lower())

    def test_every_declared_tool_refuses_rather_than_answering(self):
        import anyio

        from gulf_middle_east_compliance_server import server

        for name, arguments in (
            ("query_regional_sanctions", {"entity_name": "Example LLC"}),
            ("analyze_graph_relationships", {"node_id": "example-node"}),
            ("retrieve_memory_context", {"client_id": "example-client"}),
        ):
            with self.subTest(tool=name):
                result = anyio.run(lambda: server.mcp.call_tool(name, arguments))
                payload = json.loads(result.content[0].text)
                self.assertEqual(payload["status"], "not_implemented")
                self.assertTrue(payload["result_is_not_a_finding"])
                self.assertTrue(payload["human_review_required"])

    def test_chokepoint_tool_estimates_and_rejects_through_the_server(self):
        import anyio

        from gulf_middle_east_compliance_server import server

        def fig(low, high, source="test"):
            return {"low": low, "high": high, "source": source}

        route = {
            "name": "direct",
            "distance_nm": fig(1000, 1000),
            "speed_knots": fig(10, 10),
            "fuel_tonnes_per_sea_day": fig(30, 30),
            "fuel_price_per_tonne": fig(500, 500),
        }
        result = anyio.run(
            lambda: server.mcp.call_tool(
                "estimate_chokepoint_bypass",
                {"scenario": {"currency": "USD", "routes": [route]}},
            )
        )
        payload = json.loads(result.content[0].text)
        self.assertEqual(payload["status"], "estimate")
        self.assertTrue(payload["result_is_not_a_finding"])
        self.assertEqual(payload["routes"][0]["cost"]["total"], {"low": 62500.0, "high": 62500.0})

        bad = dict(route, distance_nm={"low": 1000, "high": 1000})
        result = anyio.run(
            lambda: server.mcp.call_tool(
                "estimate_chokepoint_bypass",
                {"scenario": {"currency": "USD", "routes": [bad]}},
            )
        )
        payload = json.loads(result.content[0].text)
        self.assertEqual(payload["status"], "invalid_input")
        self.assertTrue(payload["human_review_required"])

    def test_chokepoint_elapsed_interval_preserves_a_hard_cap_crossing(self):
        import anyio

        from gulf_middle_east_compliance_server import server

        def fig(low, high, unit):
            return {"low": low, "high": high, "unit": unit, "source": "synthetic test"}

        route = {
            "name": "scenario",
            "distance_nm": fig(10800, 10800, "nm"),
            "speed_knots": fig(15, 15, "kn"),
            "fuel_tonnes_per_sea_day": fig(30, 30, "t/day"),
            "fuel_price_per_tonne": fig(600, 600, "USD/t"),
            "waiting_days": fig(0, 6 / (24 * 60), "d"),
        }
        result = anyio.run(
            lambda: server.mcp.call_tool(
                "estimate_chokepoint_bypass",
                {"scenario": {"currency": "USD", "routes": [route]}},
            )
        )
        payload = json.loads(result.content[0].text)
        self.assertEqual(payload["status"], "estimate")
        output = payload["routes"][0]
        self.assertEqual(output["elapsed_days"], {"low": 30.0, "high": 30.0})
        bounds = output["elapsed_days_unrounded"]
        self.assertEqual(bounds["low"], 30.0)
        self.assertAlmostEqual(bounds["high"], 30 + 6 / (24 * 60))
        self.assertGreater(bounds["high"], 30.0)
        self.assertTrue(payload["human_review_required"])

    def test_record_match_tool_reports_overlap_and_rejects_through_the_server(self):
        import anyio

        from gulf_middle_east_compliance_server import server

        a = {"label": "old", "source": "registry extract A", "phones": ["+971 4 123 4567"]}
        b = {"label": "new", "source": "registry extract B", "phones": ["971-4-123-4567", "+971 4 999 0000"]}
        result = anyio.run(
            lambda: server.mcp.call_tool("compare_entity_records", {"record_a": a, "record_b": b})
        )
        payload = json.loads(result.content[0].text)
        self.assertEqual(payload["status"], "match_report")
        self.assertTrue(payload["result_is_not_a_finding"])
        self.assertTrue(payload["human_review_required"])
        self.assertEqual(payload["summary"]["exact_match_count"], 1)

        result = anyio.run(
            lambda: server.mcp.call_tool(
                "compare_entity_records",
                {"record_a": dict(a, source=""), "record_b": b},
            )
        )
        payload = json.loads(result.content[0].text)
        self.assertEqual(payload["status"], "invalid_input")

    def test_structured_contract_cannot_approve_or_enforce(self):
        schema = json.loads((ROOT / "schemas" / "compliance-decision.schema.json").read_text())
        serialized = json.dumps(schema).lower()
        self.assertNotIn('"approve"', serialized)
        self.assertNotIn('"block"', serialized)
        self.assertNotIn("freeze_funds", serialized)
        self.assertEqual(schema["properties"]["human_review_required"]["const"], True)


if __name__ == "__main__":
    unittest.main()
