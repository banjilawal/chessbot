# src/transit/dispatcher/computation/vector/dispatcher.py

"""
Module: transit.dispatcher.computation.vector.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ComputationResult
from operation import VectorComputer
from request import VectorRequest
from transit import ComputationDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="VectorRequest")

class VectorDispatcher(
    ComputationDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: VectorComputer[T]

    Provides:
        -   def execute(request: T) -> ComputationResult

    Super Class:
        ComputationDispatcher
    """
    
    def __init__(self, worker: VectorComputer[T]):
        """
        Args:
            worker: Computer[T]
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
            ComputationResult
        Raises:
            VectorDispatcherException
        """
        pass
