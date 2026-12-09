# src/production/stream/analysis/validation/account/human/envelope.py

"""
Module: production.stream.analysis.validation.account.human.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import HumanAccount
from production import AccountTraceAnalysis


class HumanAccountTraceAnalysis(AccountTraceAnalysis[HumanAccount]):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a RooAccountValidator forwarded to client validators.

    Attributes:
        firstname: str

    Provides:

    Super Class:
        RootAccountTraceAnalysis
    """
    _id: int
    _firstname: str
    _lastname: str

    def __init__(
            self,
            id: int,
            firstname: str,
            lastname: str,
            prime_extract: HumanAccountConsumable,
    ):
        """
        Args:
            id: int
            firstname: str
            lastname: str
            prime_extract: HumanAccountConsumable
        """
        super().__init__(id=id, prime_extract=prime_extract)
        self._firstname = firstname
        self._lastname = lastname
    
    @property
    def prime_extract(self) -> HumanAccountConsumable:
        return cast(HumanAccountConsumable, super().prime_extract)
    
    @property
    def firstname(self) -> str:
        return self._firstname
    
    @property
    def lasstname(self) -> str:
        return self._lastname

