# src/request/transaction/motion/maneuver/pawn/request.py

"""
Module: request.transaction.motion.maneuver.pawn.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import Path, PawnToken
from request import ManeuverRequest


class PawnManeuverRequest(ManeuverRequest):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide details about a maneuver job.

     Attributes:
        
     Provides:
     
     Super Class:
        ManeuverRequest
     """

    
    def __init__(
            self,
            id: int,
            path: Path,
            traveler: PawnToken,

    ):
        """
        Args:
            id: int
            path: Path
            traveler: PawnToken
        """
        super().__init__(id=id, path=path, traveler=traveler)
        
    @property
    def traveler(self) -> PawnToken:
        return cast(PawnToken, super().traveler)

    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, ManeuverRequest):
            return self.id == other.id
        return False