# src/request/transaction/motion/attack/request.py

"""
Module: request.transaction.motion.attack.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations



from artifcat import AttackResult
from domain import CombatantToken, Path, Square, Token
from request import MotionRequest


class AttackRequest(
    MotionRequest[
        AttackResult
    ]
):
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
        TransactionRequest
     """
    
    _victim: Token
    _location: Square


    
    def __init__(
            self,
            id: int,
            path: Path,
            attacker: Token,
            victim: CombatantToken,
    ):
        """
        Args:
            id: int
            path: Path,
            attacker: Token
            victim: CombantToken
        """
        super().__init__(id=id, path=path, traveler=attacker)
        self._victim = victim
        
    @property
    def attacker(self) -> Token:
        return super().traveler
    
    @property
    def victim(self) -> CombatantToken:
        return self._victim
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AttackRequest):
            return self.id == other.id
        return False