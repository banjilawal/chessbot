# src/transit/route/validation/router.py

"""
Module: transit.route.validation.router
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar


from artifcat import ValidationResult
from assurance import LayerToolkit
from production import ValidationTrace
from transit import EntityCarrier, Router
from util import LoggingLevelRouter

T = TypeVar("T")


class ValidationRouter(Router[ValidationResult], ABC, Generic[T]):
    """
    Role
        -   Router
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Use Carrier type to route a ProductModel to a RootModelConsumer.

    Attributes:
        toolkit: LayerToolkit[T]

    Provides:
        -   def execute(model: ProductModel[T]) -> ValidationResult[ModelCarrier[T]]
        
    Super Class:
        ModelRouter
    """
    _toolkit: LayerToolkit[T]
    
    def __init__(self, toolkit: LayerToolkit[T]):
        """
        Args:
            toolkit: LayerToolkit[T]
        """
        super().__init__()
        self._toolkit = toolkit
    
    @property
    def toolkit(self) -> LayerToolkit[T]:
        return self._toolkit
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, validation_trace: ValidationTrace[T]) -> ValidationResult[EntityCarrier[T]]:
        """
        Args:
            validation_trace: ValidationTrace[T]
        Returns:
            ValidationResult[EntityCarrier[T]]
        Raises:
            ValidationRouterException
        """
        pass