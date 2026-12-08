# src/artifact/result/transaction/attack/result.py
"""
Module: artfifact.result.transaction.attack.result
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional

from artifcat import ManeuverResult, ResultState
from domain import KillEncounter


class AttackResult(ManeuverResult):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Contains the outcome of an Attack transaction.


    Attributes:
        payload: Optional[KillEncounter]

    Provides:
        -   def success(payload: payload: KillEncounter) -> AttackResult

    Super Class:
        ManeuverResult
    """
    
    def __init__(
            self,
            state: ResultState,
            exception: Optional[Exception] = None,
            payload: Optional[KillEncounter] = None,
    ):
        """
        Args:
            state: resultState
            exception: Optional[Exception]
            payload: Optional[KillEncounter]
        """
        super().__init__(
            state=state,
            payload=payload,
            exception=exception,
        )
        """INTERNAL: Use validation methods instead of direct constructor."""
    
    @property
    def payload(self) -> Optional[KillEncounter]:
        return super().payload
    
    @property
    def is_success(self) -> bool:
        return (
            self.exception is None and
            self.payload is not None and
            self._state ==  ResultState.SUCCESS
        )
    
    @property
    def is_failure(self) -> bool:
        return (
                self.payload is None and
                self.exception is not None and
                self._state ==  ResultState.FAILURE or
                self._state ==  ResultState.TIMED_OUT
        )
    
    @property
    def is_timed_out(self) -> bool:
        return (
                self.payload is None and
                self.exception is not None and
                self._state ==  ResultState.TIMED_OUT
        )
    
    @classmethod
    def success(cls, payload: KillEncounter) -> AttackResult:
        return cls(
            payload=payload,
            state=ResultState.SUCCESS,
        )
    
    @classmethod
    def failure(cls, exception: Exception) -> AttackResult:
        return cls(
            exception=exception,
            state=ResultState.FAILURE,
        )
    
    @classmethod
    def timed_out(cls, exception: Exception) -> AttackResult:
        return cls(
            exception=exception,
            state=ResultState.TIMED_OUT,
        )


