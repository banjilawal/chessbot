# src/request/transaction/computation/topology/traversal/request.py

"""
Module: request.transaction.computation.topology.traversal.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import TraversalRank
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
        sequence_request: SequenceRequest

     Provides:

     Super Class:
        TopologyRequest
     """
    _sequence_request: SequenceRequest
    
    def __init__(self, id: int, sequence_request: SequenceRequest):
        """
        Args:
            id: int
            sequence_request: SequenceRequest
        """
        super().__init__(id=id)
        self._sequence_request = sequence_request
        
    @property
    def sequence_request(self) -> SequenceRequest:
        return self._sequence_request
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, TraversalTopologyRequest):
            return self.id == other.id
        return False