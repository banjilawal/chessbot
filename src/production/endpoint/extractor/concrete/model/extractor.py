# src/production/endpoint/extractor/concrete/model/extractor.py

"""
Module: production.endpoint.extractor.concrete.model.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from domain import Model
from production import ConcreteExtractor
from transit import ValidationDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="Model")

class ModelExtractor(ConcreteExtractor, ABC, Generic[T]):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Delivers a concrete Model which a client can use directly.

    Attributes:
        dispatcher: ValidationDispatcher[T]

    Provides:
        -   def execute(self, candidate) -> ValidationResult[T]

    Super Class:
        ConcreteExtractor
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
            ModelExtractorException
        """
        pass
    