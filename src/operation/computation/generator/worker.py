# src/operation/computation/generator/worker.py

"""
Module: operation.computation.generator.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ComputationResult
from operation import Computer
from request import TopologyRequest
from transit import TopologyPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="TopologyRequest")

class Topology(Computer[TopologyRequest], ABC, Generic[T]):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest from a set of SequenceRequests in a Space
            from a common VectorNode.

     Attributes:
         permitter: TopologyPermissionDispatcher
     
     Provides:

     Super Class:
        Computer
     """
    
    def __init__(self, permitter: TopologyPermissionDispatcher):
        """
        Args:
            permitter: TopologyPermissionDispatcher
        """
        super().__init__(permitter=permitter)
    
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
             TopologyException
        """
        pass