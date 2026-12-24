# src/request/transaction/computation/topology/offset/request.py

"""
Module: request.transaction.computation.topology.offset.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import OffsetRank, VectorNode
from request import TopologyRequest

T = TypeVar("T", bound="OffsetRank")

class OffsetTopologyRequest(TopologyRequest[T], ABC, Generic[T]):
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
        OffsetTopologyRequest
     """
    
    def __init__(self, id:int, root: VectorNode):
        """
        Args:
            id: int
            root: VectorNode
        """
        super().__init__(id=id, root=root)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, TopologyRequest):
            return self.id == other.id
        return False