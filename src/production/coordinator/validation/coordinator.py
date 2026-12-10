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
from assurance import LayerToolkit
from bootstrap import ValidationLoader
from production import ProductionCoordinator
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
        loader: ValidationLoader[T]
    
    Provides:

    Super Class:
        ProductionCoordinator
    """
    _loader: ValidationLoader[T]
    
    def __init__(
            self,
            router: ValidationRouter[T],
            loader: ValidationLoader[T],
    ):
        """
        Args:
            router: ValidationRouter[T]
            loader: ValidationLoader[T]
        """
        super().__init__(router=router)
        self._loader = loader
        
    @property
    def loader(self) -> ValidationLoader[T]:
        return self._loader
    
    @property
    def toolkit(self) -> LayerToolkit[T]:
        return self.loader.toolkit
    
    def execute(self, candidate: Any)  -> ValidationResult:
        pass
        
    




    