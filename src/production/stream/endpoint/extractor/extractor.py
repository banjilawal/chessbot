# src/production/stream/endpoint/extractor/__init__.py

"""
Module: production.stream.endpoint.extractor.__init__
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from production import ProductionEndpoint
from transit import ValidationDispatcher
from util import LoggingLevelRouter

T = TypeVar("T")

class Extractor(ProductionEndpoint, ABC, Generic[T]):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Delivers either a safe concrete DomainObject  or Blueprint which can be used directly.

    Attributes:
        dispatcher: ValidationDispatcher[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[T]

    Super Class:
        ProductionEndpoint
    """
    
    _dispatcher: ValidationDispatcher[T]
    
    def __init__(self, dispatcher: ValidationDispatcher[T]):
        """
        Args:
            dispatcher: ValidationDispatcher[T]
        """
        self._dispatcher = dispatcher
        
    @property
    def dispatcher(self) -> ValidationDispatcher[T]:
        return self._dispatcher
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[T]:
        """
        Deliver either a blueprint or concrete product which is safe to use.

        Args:
            candidate: Any
        Result:
            ValidationResult[T]
        Raises:
            ExtractorException
        """
        pass
    