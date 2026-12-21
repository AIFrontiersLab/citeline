"""Approval Gate.

Routes runs touching restricted material to a human approver before release.
"""

from multi_task_fine_tuning.components.approval_gate.adapter import ROLE, build
from multi_task_fine_tuning.components.approval_gate.config import CONFIG, ApprovalGateConfig
from multi_task_fine_tuning.components.approval_gate.errors import ApprovalGateError
from multi_task_fine_tuning.components.approval_gate.service import ApprovalGateService

__all__ = ["CONFIG", "ROLE", "build", "ApprovalGateConfig", "ApprovalGateError", "ApprovalGateService"]
