# src/transit/dispatcher/computation/topology/traversal/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.traversal.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ComputationResult
from operation import TopologyComputer
from request import TraversalTopologyRequest
from transit import TopologyDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="TraversalTopologyRequest")

class TraversalTopologyDispatcher(TopologyDispatcher[T], ABC, Generic[T]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: TopologyComputer[T]

    Provides:
        -   def  execute(self, request: T) -> ComputationResult

    Super Class:
        TopologyDispatcher
    """
    
    def __init__(self, worker: TopologyComputer[T]):
        """
        Args:
            worker: TopologyComputer[T]
        """
        super().__init__(worker=worker)
    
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
