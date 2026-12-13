# src/operation/computation/generator/traversal/generator.py

"""
Module: operation.computation.generator.traversal.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Generic, Tuple, TypeVar

from domain import TraversalRank, VectorNode
from operation import TreeRequestGenerator, SpaceProjector
from request import SequenceRequestCapsule, SequenceTreeRequest
from util import IdFactory

T = TypeVar("T", bound="TraversalRank")

class SequenceTreeRequestGenerator(
    TreeRequestGenerator[SequenceTreeRequest], 
    Generic[T]
):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest from a set of SequenceRequests in a Space
            from a common VectorNode.

     Attributes:
        step_function: SpaceProjector

     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TreeGenerator
     """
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
        super().__init__(root=root)
        self._step_function = step_function
    
    @property
    def step_function(self) -> SpaceProjector:
        return self._step_function
    
    @property
    @abstractmethod
    def sequence_requests(self) -> Tuple[SequenceRequestCapsule]:
        pass
    
    @property
    def tree_request(self) -> SequenceTreeRequest:
       return  SequenceTreeRequest(
            root=self.root,
            sequence_requests=self.sequence_requests,
            id=IdFactory.next_id(class_name="Request")
        )
