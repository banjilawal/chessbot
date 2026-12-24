# src/request/transaction/computation/topology/bishop/request.py

"""
Module: request.transaction.computation.topology.bishop.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Tuple

from domain import Bishop, VectorNode
from request import TopologyRequest


class BishopTopologyRequest(
    TopologyRequest[Bishop]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        root: VectorNode
        bishop_requests: Tuple[Bishop,]
        
     Provides:

     Super Class:
        TopologyRequest
     """
    _bishop_requests: Tuple[Bishop,]
    
    def __init__(self, id: int, root: VectorNode):
        """
        Args:
            id: int
            root: VectorNod
        """
        super().__init__(id=id, root=root)
        
    @property
    def root(self) -> VectorNode:
        return self._root
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, BishopTopologyRequest):
            return self.id == other.id
        return False