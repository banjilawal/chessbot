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
from request import SequenceRequest, TreeRequest
from util import IdFactory

T = TypeVar("T", bound="TraversalRank")

class TreeRequestGenerator(ABC, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        root: VectorNode
        step_function: SpaceProjector
        sequence_requests: Tuple[SequenceRequest]

     Provides:
     
     Super Class:
     """
    _root: VectorNode
    _step_function: SpaceProjector
    
    def __init__(
            self,
            root: VectorNode,
            step_function: SpaceProjector
    ):
        """
        Args:
            root: VectorNode
            step_function: SpaceProjector
        """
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
    
    @property
    def tree_request(self) -> TreeRequest:
        request = TreeRequest(
            root=self.root,
            sequence_requests=self.sequence_requests,
            id=IdFactory.next_id(class_name="Request")
        )
        return request
