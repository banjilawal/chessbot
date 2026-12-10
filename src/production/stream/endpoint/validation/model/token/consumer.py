# src/production/stream/endpoint/validation/token/consumer.py

"""
Module: production.stream.endpoint.validation.token.consumer
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Optional, TypeVar, cast

from artifcat import ValidationResult
from assurance import TokenLayerToolkit
from domain import Token
from production import TraceConsumer
from transit import TokenCarrier, TokenTraceAnalysis
from util import LoggingLevelRouter

T = TypeVar("T", bound="Token")


class TokenTraceConsumer(TraceConsumer[T], ABC, Generic[T]):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure a Token covered by a TokenTraceAnalysis is safe.

    Attributes:
        toolkit: TokenLayerToolkit

    Provides:
        -   def execute(trace_analysis: TokenTraceAnalysis) -> ValidationResult[TokenCarrier]

    Super Class:
        TraceConsumer
    """
    _toolkit: TokenLayerToolkit
    
    def __init__(self, toolkit: Optional[TokenLayerToolkit] | None = None):
        """
        Args:
            toolkit: Optional[TokenLayerToolkit]
        """
        super().__init__(toolkit=toolkit or TokenLayerToolkit())
        
    @property
    def toolkit(self) -> TokenLayerToolkit:
        return cast(TokenLayerToolkit, super().toolkit)
        
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, trace_analysis: TokenTraceAnalysis[T]) -> ValidationResult[TokenCarrier]:
        pass