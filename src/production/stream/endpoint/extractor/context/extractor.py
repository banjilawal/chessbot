# src/production/stream/endpoint/extractor/context/extractor.py

"""
Module: production.stream.endpoint.extractor.context.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from domain import Context
from production import Extractor
from transit import ContextValidationDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="Context")

class ContextExtractor(Extractor, ABC, Generic[T]):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Delivers a validated Context for a Builder.

    Attributes:
        dispatcher: ContextValidationDispatcher[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[T]

    Super Class:
        Extractor
    """
    
    def __init__(self, dispatcher: ContextValidationDispatcher[T]):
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
            ContextExtractorException
        """
        pass
    