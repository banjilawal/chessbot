# src/production/stream/endpoint/validation/context/model/inspector.py

"""
Module: production.stream.endpoint.validation.context.model.inspector
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from assurance import LayerToolkit
from domain import Context, ContextConsumable
from transit import ContextCarrier
from util import LoggingLevelRouter

T = TypeVar("T", bound="Context")

class ContextInspector(ABC, Generic[T]):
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
                    prime_extract: ContextConsumable,
            ) -> ValidationResult[ContextCarrier[T]]

    Super Class:
    """
    
    _toolkit: LayerToolkit
    
    def __init__(self, toolkit: LayerToolkit):
        self._toolkit = toolkit
        
    @property
    def toolkit(self) -> LayerToolkit:
        return self._toolkit
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(
            self,
            candidate: Any,
            prime_extract: ContextConsumable[T],
    ) -> ValidationResult[ContextCarrier[T]]:
        """
        Assure a candidate is a safe Context to use or build.

        Args:
            candidate: Any
            prime_extract: AccountContextConsumable
        Returns:
            ValidationResult[ContextCarrier[T]]
        Raises:
            ContextInspectorException
        """
        pass