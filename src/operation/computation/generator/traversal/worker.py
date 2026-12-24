# src/operation/computation/generator/traversal/generator.py

"""
Module: operation.computation.generator.traversal.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Optional, TypeVar

from artifcat import ComputationResult
from operation import Sequencer, Topology
from production import SequenceRequestBaser
from request import TraversalTopologyRequest
from transit import TraversalTopologyPermissionDispatcher
from util import LoggingLevelRouter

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
        baser: SequenceRequestBaser[T]

     Provides:

     Super Class:
        Topology
     """
    _sequencer: Sequencer
    _baser: SequenceRequestBaser[T]
    
    def __init__(
            self,
            permitter: TraversalTopologyPermissionDispatcher[T],
            baser: SequenceRequestBaser[T],
            sequencer: Optional[Sequencer] | None = None,
    ):
        """
        Args:
            permitter: TraversalTopologyPermissionDispatcher[T]
            baser: SequenceRequestBaser[T]
            sequencer: Optional[Sequencer]
        """
        super().__init__(permitter=permitter)
        self._sequencer = sequencer or Sequencer()
        self._baser = baser
    
    @property
    def sequencer(self) -> Sequencer:
        return self._sequencer
    
    @property
    def baser(self) :
        return self._baser
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        """
        Get the next Vector using addition.

        Args:
            request: T
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
             TraversalopologyException
        """
        pass
    
