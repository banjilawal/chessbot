# src/production/stream/endpoint/validation/consumer.py

"""
Module: production.stream.endpoint.validation.consumer
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ValidationResult, ValidationTraceAnalysis
from assurance import LayerToolkit
from domain import Model
from production import ProductionEndpoint
from transit import ModelCarrier
from util import LoggingLevelRouter

T = TypeVar("T", bound="Model")


class TraceConsumer(ProductionEndpoint, ABC, Generic[T]):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure a subclass instance covered by a ValidationTraceAnalysis is safe.

    Attributes:
        toolkit: LayerToolkit[T]

    Provides:
        -   def execute(
                        trace_analysis: ValidationTraceAnalysis[T]
            ) -> ValidationResult[ModelCarrier[T]]

    Super Class:
        ProductionEndpoint
    """
    _toolkit: LayerToolkit[T]
    
    def __init__(self, toolkit: LayerToolkit[T]):
        """
        Args:
            toolkit: LayerToolkit[T]
        """
        self._toolkit = toolkit
        
    @property
    def toolkit(self) -> LayerToolkit:
        return self._toolkit
        
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, trace_analysis: ValidationTraceAnalysis[T]) -> ValidationResult[ModelCarrier[T]]:
        """
        Assure the subclass properties can assemble a safe subclass Carrier.

        Args:
             trace_analysis: ValidationTraceAnalysis[T]
        Returns:
            ValidationResult[ModelCarrier[T]]
        Raises:
            TraceConsumerException
        """
        pass