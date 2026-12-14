# src/production/stream/endpoint/extractor/blueprint/struct/extractor.py

"""
Module: production.stream.endpoint.extractor.blueprint.struct.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from domain import StructBlueprint
from production import BlueprintExtractor
from transit import ValidationDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="StructBlueprint")

class StructBlueprintExtractor(BlueprintExtractor, ABC, Generic[T]):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe StructBlueprint which a StructBuilder can use.

    Attributes:
        dispatcher: ValidationDispatcher[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[T]

    Super Class:
        BlueprintExtractor
    """
    
    def __init__(self, dispatcher: ValidationDispatcher[T]):
        """
        Args:
            dispatcher: ValidationDispatcher[T]
        """
        super().__init__(dispatcher=dispatcher)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[T]:
        """
        Deliver a safe StructBlueprint which a StructBuilder can use.

        Args:
            candidate: Any
        Result:
            ValidationResult[T]
        Raises:
            StructBlueprintExtractorException
        """
        pass
    