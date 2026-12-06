# src/transit/dispatcher/computation/topology/pawn/developed/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.pawn.developed.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ComputationResult
from request import DevelopedTopologyRequest
from transit import PawnTopologyDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="DevelopedTopologyRequest")

class DevelopedTopologyDispatcher(PawnTopologyDispatcher[T], ABC, Generic[T]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: DevelopedTopology[T]

    Provides:
        -   def  execute(self, request: T) -> ComputationResult

    Super Class:
        PawnTopologyDispatcher
    """
    
    def __init__(self, worker: DevelopedTopology[T]):
        """
        Args:
            worker: DevelopedTopology[T]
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
            DevelopedTopologyDispatcherException
        """
        pass
