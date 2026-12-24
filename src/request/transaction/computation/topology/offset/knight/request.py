# src/request/transaction/computation/topology/offset/knight/request.py

"""
Module: request.transaction.computation.topology.offset.knight.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import Knight, Vector
from request import OffsetTopologyRequest


class KnightTopologyRequest(
    OffsetTopologyRequest[Knight]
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
        OffsetTopologyRequest
     """
    
    def __init__(self, id: int, origin: Vector):
        """
        Args:
            id: int
            origin: VectorNode
        """
        super().__init__(id=id, origin=origin)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, KnightTopologyRequest):
            return self.id == other.id
        return False