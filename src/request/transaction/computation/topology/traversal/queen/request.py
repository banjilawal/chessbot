# src/request/transaction/computation/topology/traversal/queen/request.py

"""
Module: request.transaction.computation.topology.traversal.queen.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import Queen, Vector
from request import TraversalTopologyRequest


class QueenTopologyRequest(
    TraversalTopologyRequest[Queen]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        origin: Vector
        
     Provides:

     Super Class:
        TraversalTopologyRequest
     """
    
    def __init__(self, id: int, origin: Vector):
        """
        Args:
            id: int
            origin: VectorNod
        """
        super().__init__(id=id, origin=origin)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, QueenTopologyRequest):
            return self.id == other.id
        return False