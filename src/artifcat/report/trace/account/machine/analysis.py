# src/artifact/report/trace/account/machine/envelope.py

"""
Module: artifact.report.trace.account.machine.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import AccountTraceAnalysis
from domain import MachineAccount


class MachineAccountTraceAnalysis(
    AccountTraceAnalysis[
        MachineAccount
    ]
):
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
            validation_trace: MachineAccountConsumable,
    ):
        """
        Args:
            id: int
            name: str
            validation_trace: MachineAccountConsumable
        """
        super().__init__(id=id, validation_trace=validation_trace)
        self._name = name
    
    @property
    def validation_trace(self) -> MachineAccountConsumable:
        return cast(MachineAccountConsumable, super().validation_trace)
    
    @property
    def name(self) -> str:
        return self._name

