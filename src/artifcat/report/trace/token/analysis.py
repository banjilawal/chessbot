# src/artifact/report/trace/token/analysis.py

"""
Module: artifact.report.trace.token.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, cast

from artifcat import ValidationTraceAnalysis
from domain import (
    Footstep, Formation, HomeSquare, Team, Token, TokenDeployment,
)
from trace import TokenTrace
from transit import CombatantTokenCarrier, KingTokenCarrier, PawnTokenCarrier

class TokenTraceAnalysis(
    ValidationTraceAnalysis[Token]
):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a TokenValidator forwarded to client validators.

    Attributes:
        id: int
        team: Team
        footstep: Footstep
        formation: Formation
        home_square: HomeSquare
        deployment: TokenDeployment
        validation_trace: TokenTrace
        
        verified_fields:  Dict[str, Any]
        for_combatant_token_consumer: bool
        for_pawn_token_consumer: bool
        for_king_token_consumer: bool
        
    Provides:

    Super Class:
        ValidationTraceAnalysis
    """
    _id: int
    _team: Team
    _footstep: Footstep
    _formation: Formation
    _home_square: HomeSquare
    _deployment: TokenDeployment

    def __init__(
            self,
            id: int,
            team: Team,
            footstep: Footstep,
            formation: Formation,
            home_square: HomeSquare,
            deployment: TokenDeployment,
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
            validation_trace: TokenTrace
        """
        super().__init__(validation_trace=validation_trace)
        self._id = id
        self._team = team
        self._footstep = footstep
        self._formation = formation
        self._home_square = home_square
        self._deployment = deployment
    
    @property
    def validation_trace(self) -> TokenTrace:
        return cast(TokenTrace, super().validation_trace)

    @property
    def verified_fields(self) -> Dict[str, Any]:
        return {
            "id": self._id,
            "team": self._team,
            "footstep": self._footstep,
            "formation": self._formation,
            "home_square": self._home_square,
            "deployment": self._deployment,
        }

    @property
    def for_combatant_token_consumer(self) -> bool:
        return isinstance(self._validation_trace.reference, CombatantTokenCarrier)
    
    @property
    def for_pawn_token_consumer(self) -> bool:
        return isinstance(self._validation_trace.reference, PawnTokenCarrier)
    
    @property
    def for_king_token_consumer(self) -> bool:
        return isinstance(self._validation_trace.reference, KingTokenCarrier)
    

