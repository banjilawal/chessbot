# src/production/coordinator/validation/coordinator.py

"""
Module: production.coordinator.validation.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from production import ProductionCoordinator, ValidationTracer
from transit import ValidationRouter

T = TypeVar("T")

class ValidationCoordinator(
    ProductionCoordinator[ValidationResult], ABC, Generic[T]
):
    """
    Role
        -   Coordinator

    Responsibilities:
        1.  Run different validation lines for each of an Object's subclasses.
        
    Attributes:
        router: ValidationRouter[T]
        source: ValidationTraceAnalyzer[T]
    
    Provides:

    Super Class:
        ProductionCoordinator
    """
    _source: ValidationTracer[T]
    
    def __init__(
            self,
            router: ValidationRouter[T],
            source: ValidationTracer[T]
    ):
        """
        Args:
            router: ValidationRouter[T]
            source: ValidationTraceAnalyzer[T]
        """
        super().__init__(router=router)
        self._source = source
    
    @property
    def source(self) -> ValidationTracer[T]:
        return self._source
    
    def execute(self, candidate: Any)  -> ValidationResult:
        pass
        
    




    