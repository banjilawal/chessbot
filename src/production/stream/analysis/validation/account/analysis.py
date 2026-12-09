# src/production/stream/analysis/validation/account/envelope.py

"""
Module: production.stream.analysis.validation.account.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar, cast

from domain import Account
from production import TraceAnalysis

T = TypeVar("T", bound="Account")

class AccountTraceAnalysis(TraceAnalysis[T], Generic[T]):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a RooAccountValidator forwarded to client validators.

    Attributes:
        id: int
        prime_extract: AccountConsumable[T]

    Provides:

    Super Class:
        Envelope
    """
    _id: int

    def __init__(
            self,
            id: int,
            prime_extract: AccountConsumable[T],
    ):
        """
        Args:
            id: int
            prime_extract: AccountConsumable[T]
        """
        super().__init__(prime_extract=prime_extract)
        self._id = id
    
    @property
    def prime_extract(self) -> AccountConsumable[T]:
        return cast(AccountConsumable[T], super().prime_extract)
    
    @property
    def id(self) -> int:
        return self._id
    
    @property
    def for_machine_account_consumer(self) -> bool:
        return isinstance(self._prime_extract.reference, MachineAccountCarrier)
    
    @property
    def for_human_account_consumer(self) -> bool:
        return isinstance(self._prime_extract.reference, HumanAccountCarrier)

