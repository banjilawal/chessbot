# src/operation/computation/worker.py

"""
Module: operation.computation.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ComputationResult
from operation import Worker
from request import ComputationRequest
from transit import ComputationPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="ComputationRequest")


class Computer(Worker[ComputationResult], ABC, Generic[T]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a ComputationRequest

    Attributes:
        permitter: ComputationPermissionDispatcher
        
    Provides:
        -   def execute(request: T) -> ComputationResult

    Super Class:
        Worker
    """
    
    def __init__(self, permitter: ComputationPermissionDispatcher):
        """
        Args:
            permitter: ComputationPermissionDispatcher
        """
        super().__init__(permitter=permitter)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        """
        Args:
            request: T
        Result:
            ComputationResult
        Raises:
            ComputerException
        """
        pass