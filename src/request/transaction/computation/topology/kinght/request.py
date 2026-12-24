# src/request/transaction/computation/topology/knight/request.py

"""
Module: request.transaction.computation.topology.knight.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Tuple

from domain import Knight, VectorNode
from request import TopologyRequest


class KnightTopologyRequest(
    TopologyRequest[Knight]
):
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
        TopologyRequest
     """
    _knight_requests: Tuple[Knight,]
    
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
        if isinstance(other, KnightTopologyRequest):
            return self.id == other.id
        return False