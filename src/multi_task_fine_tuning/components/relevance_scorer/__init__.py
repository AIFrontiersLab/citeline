"""Relevance Scorer.

Scores query-candidate relevance with a deterministic BM25-style reference model.
"""

from multi_task_fine_tuning.components.relevance_scorer.adapter import ROLE, build
from multi_task_fine_tuning.components.relevance_scorer.config import CONFIG, RelevanceScorerConfig
from multi_task_fine_tuning.components.relevance_scorer.errors import RelevanceScorerError
from multi_task_fine_tuning.components.relevance_scorer.service import RelevanceScorerService

__all__ = ["CONFIG", "ROLE", "build", "RelevanceScorerConfig", "RelevanceScorerError", "RelevanceScorerService"]
