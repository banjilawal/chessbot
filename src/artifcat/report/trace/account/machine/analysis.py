# src/artifact/report/trace/account/machine/analysis.py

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
from trace import MachineAccountTrace


class MachineAccountTraceAnalysis(
    AccountTraceAnalysis[
        MachineAccount
    ]
):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a AccountValidator forwarded to client validators.

    Attributes:
        name: str

    Provides:

    Super Class:
        AccountTraceAnalysis
    """
    _id: int
    _name: str

    def __init__(
            self,
            id: int,
            name: str,
            validation_trace: MachineAccountTrace,
    ):
        """
        Args:
            id: int
            name: str
            validation_trace: MachineAccountTrace
        """
        super().__init__(id=id, validation_trace=validation_trace)
        self._name = name
    
    @property
    def validation_trace(self) -> MachineAccountTrace:
        return cast(MachineAccountTrace, super().validation_trace)
    
    @property
    def name(self) -> str:
        return self._name

