# src/operation/computation/generator/traversal/generator.py

"""
Module: operation.computation.generator.traversal.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from operation import Sequencer, Topology
from request import TraversalTopologyRequest

T = TypeVar("T", bound="TraversalTopologyRequest")

class TraversalTopology(Topology[T], ABC, Generic[T]):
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
        TraversalTopology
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
    
