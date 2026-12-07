# src/request/transaction/computation/tree/request.py

"""
Module: request.transaction.computation.tree.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Tuple

from domain import VectorNode
from request import ComputationRequest, SequenceRequest


class TreeRequest(ComputationRequest[SequenceRequest]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        root: VectorNode
        sequence_request_set: Tuple[SequenceRequest,]
        
     Provides:

     Super Class:
        ComputationRequest
     """
    _root: VectorNode
    _sequence_request_set: Tuple[SequenceRequest,]
    
    def __init__(
            self,
            id: int,
            root: VectorNode,
            sequence_request_set: Tuple[SequenceRequest,] | None = None,
    ):
        """
        Args:
            id: int
            sequence_request_set: Tuple[SequenceRequest,]
        """
        super().__init__(id)
        self._root = root
        self._sequence_request_set = sequence_request_set or Tuple()
        
    @property
    def root(self) -> VectorNode:
        return self._root
        
    @property
    def sequence_request_set(self) -> Tuple[SequenceRequest,]:
        return self._sequence_request_set
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, TreeRequest):
            return self.id == other.id
        return False