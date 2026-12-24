# src/request/transaction/computation/topology/offset/pawn/developed/request.py

"""
Module: request.transaction.computation.topology.offset.pawn.developed.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import VectorNode
from request import PawnTopologyRequest


class DevelopedPawnTopologyRequest(PawnTopologyRequest):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        root: VectorNode
        
     Provides:

     Super Class:
        PawnTopologyRequest
     """
    
    def __init__(self, id: int, root: VectorNode):
        """
        Args:
            id: int
            root: VectorNod
        """
        super().__init__(id=id, root=root)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, PawnTopologyRequest):
            return self.id == other.id
        return False