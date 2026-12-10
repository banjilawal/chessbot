# src/artifact/report/trace/account/envelope.py

"""
Module: artifact.report.trace.account.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar, cast

from artifcat import ValidationTraceAnalysis
from domain import Account
from transit import HumanAccountCarrier, MachineAccountCarrier

T = TypeVar("T", bound="Account")

class AccountValidationTraceAnalysis(
    ValidationTraceAnalysis[T], 
    Generic[T]
):
    """
    Role
        -   Reporting

    Responsibilities:
        1.  Transient object which holds intermediate data refined during a multistage
            validation process.

    Attributes:
        id: int
        validation_trace: ValidationTrace[T]

    Provides:

    Super Class:
        ValidationTraceAnalysis
    """

    _id: int

    def __init__(
            self,
            id: int,
            validation_trace: AccountValidationTrace[T],
    ):
        """
        Args:
            id: int
            validation_trace: AccountValidationTrace[T]
        """
        super().__init__(validation_trace=validation_trace)
        self._id = id
    
    @property
    def id(self) -> int:
        return self._id
    
    @property
    def validation_trace(self) ->  AccountValidationTrace[T][T]:
        return cast(AccountValidationTrace[T], super().validation_trace)
    
    @property
    def for_machine_account_consumer(self) -> bool:
        return isinstance(self.validation_trace.reference, MachineAccountCarrier)
    
    @property
    def for_human_account_consumer(self) -> bool:
        return isinstance(self._validation_trace.reference, HumanAccountCarrier)

