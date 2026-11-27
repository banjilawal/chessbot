# src/production/endpoint/validation/context/node/inspector.py

"""
Module: production.endpoint.validation.context.node.inspector
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from assurance import LayerToolkit
from domain import Context, NodeContext
from transit import ContextCarrier
from util import LoggingLevelRouter

T = TypeVar("T", bound="NodeContext")

class NodeContextInspector(Context[T], ABC, Generic[T]):
    """
    Role
        - Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure a ContextCarrier and its payload are safe to use.

    Attributes:
        toolkit: LayerToolkit

    Provides:
        -   def execute(
                    candidate: Any,
                    prime_extract: ContextPrimeExtract,
            ) -> ValidationResult[ContextCarrier[T]]

    Super Class:
        NodeContext
    """
    
    def __init__(self, toolkit: LayerToolkit):
        super().__init__(toolkit=toolkit)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(
            self,
            candidate: Any,
            prime_extract: NodeContextPrimeExtract[T],
    ) -> ValidationResult[NodeContextCarrier[T]]:
        """
        Assure a candidate is a safe Context to use or build.

        Args:
            candidate: Any
            prime_extract: VectorContextPrimeExtract
        Returns:
            ValidationResult[ContextCarrier[T]]
        Raises:
            ContextInspectorException
        """
        pass