# src/request/transaction/computation/topology/traversal/request.py

"""
Module: request.transaction.computation.topology.traversal.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Tuple, TypeVar

from domain import TraversalRank, VectorNode
from operation import SpaceProjector
from request import SequenceRequest, TopologyRequest

T = TypeVar("T", bound="TraversalRank")

class TraversalTopologyRequest(TopologyRequest, ABC, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        root: VectorNode
        step_function: SpaceProjector
        sequence_requests: Tuple[SequenceRequest]

     Provides:
     
     Super Class:
        TopologyRequest
     """
    _root: VectorNode
    _step_function: SpaceProjector
    
    def __init__(
            self,
            id: int,
            root: VectorNode,
            step_function: SpaceProjector
    ):
        """
        Args:
            id: int
            root: VectorNode
            step_function: SpaceProjector
        """
        super().__init__(id=id)
        self._root = root
        self._step_function = step_function
        
    @property
    def root(self) -> VectorNode:
        return self._root
    
    @property
    def step_function(self) -> SpaceProjector:
        return self._step_function
    
    @property
    @abstractmethod
    def sequence_requests(self) -> Tuple[SequenceRequest]:
        pass
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, TraversalTopologyRequest):
            return self.id == other.id
        return False