# src/transit/dispatcher/computation/topology/traversal/distance/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.traversal.distance.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from artifcat import ComputationResult
from operation import DistanceComputer
from request import DistanceRequest
from transit import TraversalTopologyDispatcher
from util import LoggingLevelRouter

T =TypeVar("T", bound="DistanceRequest")

class DistanceDispatcher(TraversalTopologyDispatcher[T], ABC, Generic[T]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: DistanceComputer[T]

    Provides:
        -   def  execute(request: T) -> ComputationResult

    Super Class:
        TraversalTopologyDispatcher
    """
    
    def __init__(self, worker: DistanceComputer[T]):
        """
        Args:
            worker: DistanceComputer[T]
        """
        super().__init__(worker=worker)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        """
        Send DistanceRequest to a worker.

        Args:
            request: DistanceRequest
        Result:
            ComputationResult[Scalar]
        Raises:
            DistanceDispatcherException
        """
        pass
