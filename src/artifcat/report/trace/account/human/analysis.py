# src/artifact/report/trace/account/human/analysis.py

"""
Module: artifact.report.trace.account.human.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, cast

from artifcat import AccountTraceAnalysis
from domain import HumanAccount
from trace import HumanAccountTrace


class HumanAccountTraceAnalysis(
    AccountTraceAnalysis
):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from an AccountValidator forwarded to client validators.

    Attributes:
        verified_fields: Dict[str, Any]
        validation_trace: HumanAccountTrace

    Provides:

    Super Class:
        AccountTraceAnalysis
    """
    _firstname: str
    _lastname: str
    _email: str

    def __init__(
            self,
            id: int,
            firstname: str,
            lastname: str,
            email: str,
            validation_trace: HumanAccountTrace,
    ):
        """
        Args:
            id: int
            firstname: str
            lastname: str
            email: str
            validation_trace: HumanAccountTrace
        """
        super().__init__(id=id, validation_trace=validation_trace)
        self._firstname = firstname
        self._lastname = lastname
        self._email = email
    
    @property
    def validation_trace(self) -> HumanAccountTrace:
        return cast(HumanAccountTrace, super().validation_trace)
    
    @property
    def verified_fields(self) -> Dict[str, Any]:
        table = super().verified_fields
        
        # --- Append downstream properties. ---#
        table["email"] = self._email,
        table["firstname"] = self._firstname,
        table["lastname"] = self._lastname,
        return table

