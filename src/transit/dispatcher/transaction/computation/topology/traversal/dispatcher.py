# src/transit/dispatcher/computation/topology/traversal/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.traversal.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar, cast
from artifcat import ComputationResult
from operation import TraversalTopology
from request import TraversalTopologyRequest
from transit import TopologyDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="TraversalTopologyRequest")

class TraversalTopologyDispatcher(
    TopologyDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: TraversalTopology

    Provides:
        -   def execute(request: T) -> ComputationResult

    Super Class:
        TopologyDispatcher
    """
    
    def __init__(self, worker: TraversalTopology):
        """
        Args:
            worker: TraversalTopology
        """
        super().__init__(worker=worker)
        
    @property
    def worker(self) -> TraversalTopology:
        return cast(TraversalTopology, super().worker)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        """
        Distribute ComputationRequests among workers then forward the results.

        Args:
            request: T
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
            TraversalTopologyDispatcherException
        """
        pass
