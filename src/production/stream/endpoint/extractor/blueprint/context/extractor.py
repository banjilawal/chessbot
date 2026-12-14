# src/production/stream/endpoint/extractor/blueprint/context/extractor.py

"""
Module: production.stream.endpoint.extractor.context.blueprint.context.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from domain import ContextBlueprint
from production import BlueprintExtractor
from transit import ContextValidationDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="ContextBlueprint")

class ContextBlueprintExtractor(BlueprintExtractor, ABC, Generic[T]):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe ContextBlueprint which a ContextBuilder can use.

    Attributes:
        dispatcher: ContextValidationDispatcher[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[T]

    Super Class:
        BlueprintExtractor
    """
    
    def __init__(self, dispatcher: ContextValidationDispatcher[T]):
        super().__init__(dispatcher=dispatcher)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[T]:
        """
        Deliver a safe ContextBlueprint which a ContextBuilder can use.

        Args:
            candidate: Any
        Result:
            ValidationResult[T]
        Raises:
            ContextBlueprintExtractor
        """
        pass
    