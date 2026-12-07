# src/operation/computation/topology/traversal/worker.py

"""
Module: operation.computation.topology.traversal.worer
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Optional, TypeVar, cast

from artifcat import ComputationResult
from operation import TopologyComputer, TreeComputer
from request import TraversalTopologyRequest
from transit import TraversalTopologyPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="TraversalTopologyRequest")


class TraversalTopology(TopologyComputer[T], ABC, Generic[T]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a TraversalTopologyRequest

    Attributes:
        permitter: raversalTopologyPermissionDispatcher
        tree_computer: TreeComputer
        
    Provides:
        -   def execute(request: TraversalTopologyRequest) -> ComputationResult

    Super Class:
        TopologyComputer
    """
    _tree_computer: TreeComputer
    
    def __init__(
            self,
            permitter: TraversalTopologyPermissionDispatcher,
            tree_computer: Optional[TreeComputer] | None = None,
    ):
        """
        Args:
            permitter: raversalTopologyPermissionDispatcher
            tree_computer: Optional[TreeComputer]
        """
        super().__init__(permitter=permitter)
        self._tree_computer = tree_computer or TreeComputer()
        
    @property
    def tree_computer(self) -> TreeComputer:
        return self._tree_computer
    
    @property
    def permitter(self) -> TraversalTopologyPermissionDispatcher:
        return cast(TraversalTopologyPermissionDispatcher, super().permitter)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: TraversalTopologyRequest) -> ComputationResult:
        """
        Generate a VectorNodeTree from a TraversalTopologyRequest.
        
        Args:
             request: TraversalTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
            TraversalTopologException
        """
        pass