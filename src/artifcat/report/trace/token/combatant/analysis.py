# src/artifact/report/trace/token/combatant/analysis.py

"""
Module: artifact.report.trace.token.combatant.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, Optional, cast

from artifcat import TokenTraceAnalysis
from domain import CombatantReadiness, Footstep, Formation, HomeSquare, Team, Token, TokenDeployment
from trace import CombatantTokenTrace, TokenTrace


class CombatantTokenTraceAnalysis(TokenTraceAnalysis):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a TokenValidator forwarded to client validators.

    Attributes:
        captor: Optional[Token]
        readiness: CombatantReadiness

    Provides:
    
    Super Class:
       TokenTraceAnalysis
    """
    _captor: Optional[Token]
    _readiness: CombatantReadiness

    def __init__(
            self,
            id: int,
            team: Team,
            footstep: Footstep,
            formation: Formation,
            home_square: HomeSquare,
            deployment: TokenDeployment,
            readiness: CombatantReadiness,
            validation_trace: TokenTrace,
            captor: Optional[Token] | None = None,
    ):
        """
        Args:
            id: int
            team: Team
            footstep: Footstep
            formation: Formation
            home_square: HomeSquare
            deployment: TokenDeployment
            readiness: CombatantReadiness
            validation_trace: TokenTrace
            captor: Optional[Token]
        """
        super().__init__(
            id=id,
            team=team,
            footstep=footstep,
            formation=formation,
            home_square=home_square,
            deployment=deployment,
            validation_trace=validation_trace,
        )
        self._captor = captor
        self._readiness = readiness
    
    @property
    def validation_trace(self) -> CombatantTokenTrace:
        return cast(CombatantTokenTrace, super().validation_trace)
    
    @property
    def verified_fields(self) -> Dict[str, Any]:
        table = super().verified_fields
        
        # --- Append downstream properties. ---#
        table["captor"] = self._captor
        table["readiness"] = self._readiness
        return table


