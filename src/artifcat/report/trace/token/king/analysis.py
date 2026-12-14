# src/artifact/report/trace/token/king/analysis.py

"""
Module: artifact.report.trace.token.king.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, cast

from artifcat import TokenTraceAnalysis
from domain import KingReadiness, Footstep, Formation, HomeSquare, Team, TokenDeployment
from trace import KingTokenTrace, TokenTrace


class KingTokenTraceAnalysis(TokenTraceAnalysis):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a TokenValidator forwarded to client validators.

    Attributes:
        readiness: KingReadiness
        captor: Optional[Token]

    Provides:

    Super Class:
       TokenTraceAnalysis
    """
    _readiness: KingReadiness

    def __init__(
            self,
            id: int,
            team: Team,
            footstep: Footstep,
            formation: Formation,
            home_square: HomeSquare,
            deployment: TokenDeployment,
            readiness: KingReadiness,
            validation_trace: TokenTrace,
    ):
        """
        Args:
            id: int
            team: Team
            footstep: Footstep
            formation: Formation
            home_square: HomeSquare
            deployment: TokenDeployment
            readiness: KingReadiness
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
        self._readiness = readiness
    
    @property
    def validation_trace(self) -> KingTokenTrace:
        return cast(KingTokenTrace, super().validation_trace)
    
    @property
    def verified_fields(self) -> Dict[str, Any]:
        table = super().verified_fields
            
        # --- Append downstream properties. ---#
        table["readiness"] = self._readiness
        return table


