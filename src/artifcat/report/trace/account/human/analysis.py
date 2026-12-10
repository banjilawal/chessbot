# src/artifact/report/trace/account/human/envelope.py

"""
Module: artifact.report.trace.account.human.analysis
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
            validation_trace: HumanAccountConsumable,
    ):
        """
        Args:
            id: int
            firstname: str
            lastname: str
            validation_trace: HumanAccountConsumable
        """
        super().__init__(id=id, validation_trace=validation_trace)
        self._firstname = firstname
        self._lastname = lastname
    
    @property
    def validation_trace(self) -> HumanAccountConsumable:
        return cast(HumanAccountConsumable, super().validation_trace)
    
    @property
    def firstname(self) -> str:
        return self._firstname
    
    @property
    def lasstname(self) -> str:
        return self._lastname

