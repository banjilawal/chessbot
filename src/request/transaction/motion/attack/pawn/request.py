# src/request/transaction/motion/attack/pawn/request.py

"""
Module: request.transaction.motion.attack.pawn.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import CombatantToken, Path, PawnToken
from request import AttackRequest


class PawnAttackRequest(AttackRequest):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides AttackWorker with a job.

     Attributes:
        victim: Token
        maneuver_request: Maneuver

     Provides:
     
     Super Class:
        ManeuverRequest
     """
    
    def __init__(
            self,
            id: int,
            path: Path,
            attacker: PawnToken,
            victim: CombatantToken,
    ):
        """
        Args:
            id: int
            path: Path,
            attacker: Token
            victim: CombantToken
        """
        super().__init__(id=id, path=path, attacker=attacker, victim=victim)
        
    @property
    def attacker(self) -> PawnToken:
        return cast(PawnToken, super().traveler)
    
    @property
    def victim(self) -> CombatantToken:
        return self._victim
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AttackRequest):
            return self.id == other.id
        return False