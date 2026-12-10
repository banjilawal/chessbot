# src/transit/route/validation/model/router.py

"""
Module: transit.route.validation.model.router
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ValidationResult, ValidationTraceAnalysis
from assurance import ModelLayerToolkit
from domain import Model
from production import ValidationTrace
from transit import ModelCarrier, ValidationRouter
from util import LoggingLevelRouter

T = TypeVar("T", bound="Model")

class ModelValidationRouter(ValidationRouter[T], ABC, Generic[T]):
    """
    Role
        -   Router
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Use Carrier type to route a ProductModel to a RootModelConsumer.

    Attributes:
        toolkit: ModelLayerToolkit[T]

    Provides:
        -   def execute(model: ProductModel[T]) -> ValidationResult[ModelCarrier[T]]
        
    Super Class:
        ValidationRouter
    """
    
    def __init__(self, toolkit: ModelLayerToolkit[T]):
        """
        Args:
            toolkit: ModelLayerToolkit[T]
        """
        super().__init__(toolkit=toolkit)
    
    @property
    def toolkit(self) -> ModelLayerToolkit[T]:
        return super().toolkit
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, trace_analysis: ValidationTraceAnalysis[T]) -> ValidationResult[ModelCarrier[T]]:
        """
        Args:
            trace_analysis: ValidationTraceAnalysis[T]
        Returns:
            ValidationResult[ValidationTraceAnalysis[T]
        Raises:
            ValidationRouterException
        """
        pass