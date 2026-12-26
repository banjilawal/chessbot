# src/transit/dispatcher/computation/topology/offset/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.offset.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ComputationResult
from operation import OffsetTopology
from request import OffsetTopologyRequest
from transit import TopologyDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="OffsetTopologyRequest")

class OffsetTopologyDispatcher(TopologyDispatcher[T], ABC, Generic[T]):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: OffsetTopology

    Provides:
        -   def execute(request: T) -> ComputationResult

    Super Class:
        TopologyDispatcher
    """
    
    def __init__(self, worker: OffsetTopology):
        """
        Args:
            worker: OffsetTopology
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
            OffsetTopologyDispatcherException
        """
        pass
