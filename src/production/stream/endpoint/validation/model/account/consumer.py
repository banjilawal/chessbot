# src/production/stream/endpoint/validation/account/consumer.py

"""
Module: production.stream.endpoint.validation.account.consumer
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Optional, TypeVar, cast

from artifcat import AccountTraceAnalysis, ValidationResult
from assurance import AccountLayerToolkit
from domain import Account
from production import TraceConsumer

from util import LoggingLevelRouter

T = TypeVar("T", bound="Account")


class AccountTraceConsumer(TraceConsumer[T], ABC, Generic[T]):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure an Account covered by an AccountValidationTraceAnalysis is safe.

    Attributes:
        toolkit: AccountLayerToolkit

    Provides:
        -   def execute(
                        trace_analysis: AccountTraceAnalysis[T]
        ) -> ValidationResult[AccountCarrier]

    Super Class:
        TraceConsumer
    """
    
    def __init__(self, toolkit: Optional[AccountLayerToolkit] | None = None):
        """
        Args:
            toolkit: Optional[AccountLayerToolkit]
        """
        super().__init__(toolkit=toolkit or AccountLayerToolkit())
        
    @property
    def toolkit(self) -> AccountLayerToolkit:
        return cast(AccountLayerToolkit, super().toolkit)
        

    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, trace_analysis: AccountTraceAnalysis[T]) -> ValidationResult:
        """
        Assure the subclass properties can assemble a safe subclass Carrier.

        Args:
             trace_analysis: AccountTraceAnalysis[T]
        Returns:
            ValidationResult[AccountCarrier[T]]
        Raises:
            AccountTraceConsumerException
        """
        pass