# src/request/transaction/computation/tree/sequence/request.py

"""
Module: request.transaction.computation.tree.sequence.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Tuple

from domain import VectorNode
from request import SequenceRequest, TreeRequest


class SequenceTreeRequest(
    TreeRequest[SequenceRequest]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        root: VectorNode
        sequence_requests: Tuple[SequenceRequest,]
        
     Provides:

     Super Class:
        TreeRequest
     """
    _sequence_requests: Tuple[SequenceRequest,]
    
    def __init__(
            self,
            id: int,
            origin: VectorNode,
            sequence_requests: Tuple[SequenceRequest,] | None = None,
    ):
        """
        Args:
            id: int
            origin: VectorNod
            sequence_request: Tuple[SequenceRequest,]
        """
        super().__init__(id=id, origin=origin)
        self._sequence_requests = sequence_requests or Tuple()
        
    @property
    def origin(self) -> VectorNode:
        return self._origin
        
    @property
    def sequence_requests(self) -> Tuple[SequenceRequest,]:
        return self._sequence_requests
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SequenceTreeRequest):
            return self.id == other.id
        return False