# src/operation/computation/generator/traversal/generator.py

"""
Module: operation.computation.generator.traversal.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Generic, Optional, Tuple, TypeVar

from domain import TraversalRank, VectorNode
from operation import Sequencer, TreeRequestGenerator, SpaceProjector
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
        sequencer: Sequencer

     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TreeGenerator
     """
    _sequencer: Sequencer
    
    def __init__(
            self,
            root: VectorNode,
            sequencer: Optional[Sequencer] | None = None,
    ):
        """
        Args:
            root: VectorNode,
            sequencer: Optional[Sequencer]
        """
        super().__init__(root=root)
        self._sequencer = sequencer or Sequencer()
    
    @property
    def sequencer(self) -> Sequencer:
        return self._sequencer
    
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
