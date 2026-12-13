"""Minimal deterministic Tool Gateway for Agentic AI teaching labs.

The model never executes tools directly. It proposes a ToolCall; this module
checks an authenticated Principal against a server-owned allowlist and policy.
Standard-library only. Replace the demo policy with your identity provider and
policy-as-code integration before any real deployment.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, Mapping
import json
import uuid


class Decision(str, Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    REQUIRE_APPROVAL = "REQUIRE_APPROVAL"


@dataclass(frozen=True)
class Principal:
    subject: str
    tenant_id: str
    roles: frozenset[str]
    scopes: frozenset[str]


@dataclass(frozen=True)
class ToolPolicy:
    name: str
    required_scopes: frozenset[str]
    allowed_roles: frozenset[str]
    risk: str
    approval_required: bool
    allowed_argument_keys: frozenset[str]
    max_payload_bytes: int = 4096


@dataclass(frozen=True)
class ToolCall:
    name: str
    arguments: Mapping[str, Any]
    tenant_id: str
    idempotency_key: str | None = None


@dataclass(frozen=True)
class PolicyResult:
    decision: Decision
    reason_code: str
    correlation_id: str


POLICIES: dict[str, ToolPolicy] = {
    "availability.check": ToolPolicy(
        name="availability.check",
        required_scopes=frozenset({"rooms:read"}),
        allowed_roles=frozenset({"teacher", "room_manager"}),
        risk="low",
        approval_required=False,
        allowed_argument_keys=frozenset(
            {"capacity_min", "equipment", "starts_at", "ends_at"}
        ),
    ),
    "reservations.confirm": ToolPolicy(
        name="reservations.confirm",
        required_scopes=frozenset({"reservations:write"}),
        allowed_roles=frozenset({"teacher", "room_manager"}),
        risk="high",
        approval_required=True,
        allowed_argument_keys=frozenset(
            {"proposal_id", "proposal_hash", "room_id", "starts_at", "ends_at"}
        ),
    ),
    "metrics.query_aggregate": ToolPolicy(
        name="metrics.query_aggregate",
        required_scopes=frozenset({"metrics:aggregate:read"}),
        allowed_roles=frozenset({"advisor", "analyst"}),
        risk="medium",
        approval_required=False,
        allowed_argument_keys=frozenset({"metric", "period", "cohort_id"}),
    ),
    "telemetry.query": ToolPolicy(
        name="telemetry.query",
        required_scopes=frozenset({"telemetry:read"}),
        allowed_roles=frozenset({"operator", "energy_analyst"}),
        risk="low",
        approval_required=False,
        allowed_argument_keys=frozenset({"asset_id", "from_utc", "to_utc", "resolution"}),
    ),
    "hvac.action.simulate": ToolPolicy(
        name="hvac.action.simulate",
        required_scopes=frozenset({"facility:simulate"}),
        allowed_roles=frozenset({"operator"}),
        risk="critical",
        approval_required=True,
        allowed_argument_keys=frozenset({"asset_id", "action", "proposal_hash"}),
    ),
}


def authorize_tool_call(
    principal: Principal,
    call: ToolCall,
    policies: Mapping[str, ToolPolicy] = POLICIES,
) -> PolicyResult:
    """Return a decision only; this function never executes the requested tool."""
    correlation_id = str(uuid.uuid4())

    policy = policies.get(call.name)
    if policy is None:
        return PolicyResult(Decision.DENY, "TOOL_NOT_ALLOWLISTED", correlation_id)

    if call.tenant_id != principal.tenant_id:
        return PolicyResult(Decision.DENY, "TENANT_MISMATCH", correlation_id)

    if not (principal.roles & policy.allowed_roles):
        return PolicyResult(Decision.DENY, "ROLE_NOT_ALLOWED", correlation_id)

    if not policy.required_scopes.issubset(principal.scopes):
        return PolicyResult(Decision.DENY, "MISSING_SCOPE", correlation_id)

    if set(call.arguments) - policy.allowed_argument_keys:
        return PolicyResult(Decision.DENY, "UNEXPECTED_ARGUMENT", correlation_id)

    try:
        payload = json.dumps(call.arguments, separators=(",", ":"), ensure_ascii=False)
    except (TypeError, ValueError):
        return PolicyResult(Decision.DENY, "ARGUMENTS_NOT_JSON_SERIALIZABLE", correlation_id)

    if len(payload.encode("utf-8")) > policy.max_payload_bytes:
        return PolicyResult(Decision.DENY, "PAYLOAD_TOO_LARGE", correlation_id)

    if policy.approval_required:
        return PolicyResult(Decision.REQUIRE_APPROVAL, "HUMAN_APPROVAL_REQUIRED", correlation_id)

    return PolicyResult(Decision.ALLOW, "POLICY_ALLOWED", correlation_id)


def main() -> None:
    teacher = Principal(
        subject="teacher-001",
        tenant_id="campus-north",
        roles=frozenset({"teacher"}),
        scopes=frozenset({"rooms:read", "reservations:write"}),
    )
    proposed = ToolCall(
        name="reservations.confirm",
        tenant_id="campus-north",
        arguments={
            "proposal_id": "proposal-123",
            "proposal_hash": "sha256:demo",
            "room_id": "R-204",
            "starts_at": "2026-12-15T13:00:00Z",
            "ends_at": "2026-12-15T15:00:00Z",
        },
        idempotency_key="task-001-confirm",
    )
    print(authorize_tool_call(teacher, proposed))


if __name__ == "__main__":
    main()
