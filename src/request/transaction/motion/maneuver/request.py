# src/request/transaction/motion/maneuver/request.py

"""
Module: request.transaction.motion.maneuver.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from artifcat import ManeuverResult
from domain import Path, Token
from request import MotionRequest


class ManeuverRequest(
    MotionRequest[
        ManeuverResult
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide details about a maneuver job.

     Attributes:
        
     Provides:
     
     Super Class:
        MotionRequest
     """

    
    def __init__(
            self,
            id: int,
            path: Path,
            traveler: Token,

    ):
        """
        Args:
            id: int
            path: Path
            traveler: Token
        """
        super().__init__(id=id, path=path, traveler=traveler)

    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, ManeuverRequest):
            return self.id == other.id
        return False