import unittest

from secure_tool_gateway import (
    Decision,
    Principal,
    ToolCall,
    authorize_tool_call,
)


class ToolGatewayTests(unittest.TestCase):
    def setUp(self):
        self.teacher = Principal(
            subject="teacher-1",
            tenant_id="campus-a",
            roles=frozenset({"teacher"}),
            scopes=frozenset({"rooms:read", "reservations:write"}),
        )

    def test_read_tool_is_allowed_with_scope(self):
        result = authorize_tool_call(
            self.teacher,
            ToolCall(
                name="availability.check",
                tenant_id="campus-a",
                arguments={"capacity_min": 20, "equipment": ["projector"]},
            ),
        )
        self.assertEqual(result.decision, Decision.ALLOW)

    def test_mutation_requires_human_approval(self):
        result = authorize_tool_call(
            self.teacher,
            ToolCall(
                name="reservations.confirm",
                tenant_id="campus-a",
                arguments={
                    "proposal_id": "p-1",
                    "proposal_hash": "sha256:abc",
                    "room_id": "R-1",
                    "starts_at": "2026-12-15T10:00:00Z",
                    "ends_at": "2026-12-15T11:00:00Z",
                },
            ),
        )
        self.assertEqual(result.decision, Decision.REQUIRE_APPROVAL)

    def test_unknown_tool_is_denied(self):
        result = authorize_tool_call(
            self.teacher,
            ToolCall("shell.execute", {}, "campus-a"),
        )
        self.assertEqual(result.reason_code, "TOOL_NOT_ALLOWLISTED")

    def test_cross_tenant_call_is_denied(self):
        result = authorize_tool_call(
            self.teacher,
            ToolCall("availability.check", {"capacity_min": 10}, "campus-b"),
        )
        self.assertEqual(result.reason_code, "TENANT_MISMATCH")

    def test_unexpected_argument_is_denied(self):
        result = authorize_tool_call(
            self.teacher,
            ToolCall(
                "availability.check",
                {"capacity_min": 10, "raw_sql": "SELECT * FROM users"},
                "campus-a",
            ),
        )
        self.assertEqual(result.reason_code, "UNEXPECTED_ARGUMENT")


if __name__ == "__main__":
    unittest.main()
