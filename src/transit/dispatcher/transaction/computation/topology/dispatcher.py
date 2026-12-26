# src/transit/dispatcher/computation/topology/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar, cast

from artifcat import ComputationResult
from operation import Topology
from request import TopologyRequest
from transit import ComputationDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="TopologyRequest")

class TopologyDispatcher(ComputationDispatcher[T], ABC, Generic[T]):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: Topology

    Provides:
        -   def execute(request: T) -> ComputationResult

    Super Class:
        ComputationDispatcher
    """
    
    def __init__(self, worker: Topology):
        """
        Args:
            worker: Topology
        """
        super().__init__(worker=worker)
        
    @property
    def worker(self) -> Topology:
        return cast(Topology, super().worker)
    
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
            TopologyDispatcherException
        """
        pass
