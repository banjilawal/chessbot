# src/request/transaction/computation/topology/offset/request.py

"""
Module: request.transaction.computation.topology.offset.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from collection import VectorBasis
from domain import VectorNode
from request import TopologyRequest


class OffsetTopologyRequest(TopologyRequest[VectorBasis]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        offsets: VectorBasis
        
     Provides:

     Super Class:
        TopologyRequest
     """
    _basis: VectorBasis
    
    def __init__(
            self,
            id: int,
            root: VectorNode,
            basis: VectorBasis,
    ):
        """
        Args:
            id: int
            root: VectorNode
            basis: VectorBasis
        """
        super().__init__(id=id, root=root)
        self._basis = basis
        
    @property
    def basis(self) -> VectorBasis:
        return self._basis
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, OffsetTopologyRequest):
            return self.id == other.id
        return False