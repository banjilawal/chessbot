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
from production import SequenceRequestTupler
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

     Provides:

     Super Class:
        TraversalTopology
     """
    _sequencer: Sequencer
    _request_tupler: SequenceRequestTupler[T]
    
    def __init__(
            self,
            permitter: TraversalTopologyPermissionDispatcher[T],
            request_tupler: SequenceRequestTupler[T],
            sequencer: Optional[Sequencer] | None = None,
    ):
        """
        Args:
            permitter: TraversalTopologyPermissionDispatcher[T]
            request_tupler: SequenceRequestTupler[T]
            sequencer: Optional[Sequencer]
        """
        super().__init__(permitter=permitter)
        self._sequencer = sequencer or Sequencer()
        self._request_tupler = request_tupler
    
    @property
    def sequencer(self) -> Sequencer:
        return self._sequencer
    
    @property
    def request_tupler(self) :
        return self._request_tupler
    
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
    
