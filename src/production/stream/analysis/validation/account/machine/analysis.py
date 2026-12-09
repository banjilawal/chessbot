# src/production/stream/analysis/validation/account/machine/envelope.py

"""
Module: production.stream.analysis.validation.account.machine.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import MachineAccount
from production import AccountTraceAnalysis


class MachineAccountTraceAnalysis(AccountTraceAnalysis[MachineAccount]):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a RooAccountValidator forwarded to client validators.

    Attributes:
        name: str

    Provides:

    Super Class:
        RootAccountTraceAnalysis
    """
    _id: int
    _name: str

    def __init__(
            self,
            id: int,
            name: str,
            prime_extract: MachineAccountConsumable,
    ):
        """
        Args:
            id: int
            name: str
            prime_extract: MachineAccountConsumable
        """
        super().__init__(id=id, prime_extract=prime_extract)
        self._name = name
    
    @property
    def prime_extract(self) -> MachineAccountConsumable:
        return cast(MachineAccountConsumable, super().prime_extract)
    
    @property
    def name(self) -> str:
        return self._name

