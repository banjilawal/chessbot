# src/artifact/report/trace/token/pawn/analysis.py

"""
Module: artifact.report.trace.token.pawn.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, Optional, cast

from artifcat import CombatantTokenTraceAnalysis
from domain import (
    CombatantReadiness, Footstep, Formation, HomeSquare, Persona, PromotionState, Rank, Team,
    Token, TokenDeployment
)
from trace import PawnTokenTrace, TokenTrace


class PawnTokenTraceTraceAnalysis(
    CombatantTokenTraceAnalysis
):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a TokenValidator forwarded to client validators.

    Attributes:
        rank: Rank
        promotion_persona: Persona
        promotion_state: PromotionState

    Provides:

    Super Class:
       CombatantTokenTraceAnalysis
    """
    _rank: Rank
    _promotion_persona: Persona
    _promotion_state: PromotionState

    def __init__(
            self,
            id: int,
            team: Team,
            rank: Rank,
            footstep: Footstep,
            formation: Formation,
            home_square: HomeSquare,
            deployment: TokenDeployment,
            promotion_persona: Persona,
            readiness: CombatantReadiness,
            promotion_state: PromotionState,
            validation_trace: TokenTrace,
            captor: Optional[Token] | None = None,
    ):
        """
        Args:
            id: int
            team: Team
            rank: Rank
            footstep: Footstep
            formation: Formation
            home_square: HomeSquare
            deployment: TokenDeployment
            readiness: PawnReadiness
            promotion_persona: Persona
            promotion_state: PromotionState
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
            captor=captor,
            readiness=readiness,
        )
        self._rank = rank
        self._promotion_persona = promotion_persona
        self._promotion_state = promotion_state
    
    @property
    def validation_trace(self) -> PawnTokenTrace:
        return cast(PawnTokenTrace, super().validation_trace)
    
    @property
    def verified_fields(self) -> Dict[str, Any]:
        table = super().verified_fields
            
        # --- Append downstream properties. ---#
        table["rank"] = self._rank
        table["promotion_persona"] = self._promotion_persona
        table["promotion_state"] = self._promotion_state
        return table


