# src/production/endpoint/extractor/blueprint/extractor.py

"""
Module: production.endpoint.extractor.blueprint.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from domain import Blueprint
from production import Extractor
from transit import ValidationDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="Blueprint")

class BlueprintExtractor(Extractor, ABC, Generic[T]):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Delivers a validated Blueprint which a Fabricator can use directly.

    Attributes:
        dispatcher: ValidationDispatcher[T]

    Provides:
        -   def execute(self, candidate) -> ValidationResult[T]

    Super Class:
        Extractor
    """
    
    def __init__(self, dispatcher: ValidationDispatcher[T]):
        super().__init__(dispatcher=dispatcher)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[T]:
        """
        Extract an Account safe to use.

        Args:
            candidate: Any
        Result:
            ValidationResult[T]
        Raises:
            BlueprintExtractorException
        """
        pass
    