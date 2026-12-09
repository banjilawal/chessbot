# src/production/stream/analysis/validation/token/envelope.py

"""
Module: production.stream.analysis.validation.token.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import (
    Footstep, Formation, HomeSquare, Team, Token, TokenDeployment,

)
from production import TraceAnalysis, TokenTrace
from transit import CombatantTokenCarrier, KingTokenCarrier, PawnTokenCarrier


class TokenTraceAnalysis(TraceAnalysis[Token]):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a RooTokenValidator forwarded to client validators.

    Attributes:
        id: int
        team: Team
        footstep: Footstep
        formation: Formation
        home_square: HomeSquare
        deployment: TokenDeployment
        prime_extract: TokenConsumable

    Provides:

    Super Class:
        Envelope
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
            prime_extract: TokenTrace,
    ):
        """
        Args:
            id: int
            team: Team
            footstep: Footstep
            formation: Formation
            home_square: HomeSquare
            deployment: TokenDeployment
            prime_extract: TokenConsumable
        """
        super().__init__(prime_extract=prime_extract)
        self._id = id
        self._team = team
        self._footstep = footstep
        self._formation = formation
        self._home_square = home_square
        self._deployment = deployment
    
    @property
    def prime_extract(self) -> TokenTrace:
        return cast(TokenTrace, super().prime_extract)
    
    @property
    def id(self) -> int:
        return self._id
    
    @property
    def team(self) -> Team:
        return self._team
    
    @property
    def footstep(self) -> Footstep:
        return self._footstep
    
    @property
    def formation(self) -> Formation:
        return self._formation
    
    @property
    def home_square(self) -> HomeSquare:
        return self._home_square
    
    @property
    def deployment(self) -> TokenDeployment:
        return self._deployment
    
    @property
    def for_combatant_token_consumer(self) -> bool:
        return isinstance(self._prime_extract.reference, CombatantTokenCarrier)
    
    @property
    def for_pawn_token_consumer(self) -> bool:
        return isinstance(self._prime_extract.reference, PawnTokenCarrier)
    
    @property
    def for_king_token_consumer(self) -> bool:
        return isinstance(self._prime_extract.reference, KingTokenCarrier)

