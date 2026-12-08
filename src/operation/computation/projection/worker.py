# src/operation/computation/projection/worker.py

"""
Module: operation.computation.projection.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Generic, Optional, TypeVar

from artifcat import ComputationResult
from controller import VectorComputationController
from fabrication import VectorBuilder
from operation import Computer
from request import ProjectionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="ProjectionRequest")

class SpaceProjector(Computer[T], Generic[T]):
    """
    Role:
        -   Computation

    Responsibilities:
        1.  Stepping function which computes the next VectorNode from the current position.

    Attributes:
        vector_builder: VectorBuilder
        compute: VectorComputationController
        permitter: SpaceProjectionPermissionDispatcher

    Provides:
        def execute(request: T) -> ComputationResult

    Super Class:
        Computer
    """
    _vector_builder: VectorBuilder
    _compute: VectorComputationController

    
    def __init__(
            self,
            permitter: SpaceProjectionPermissionDispatcher,
            vector_builder: Optional[VectorBuilder] | None = None,
            compute: Optional[VectorComputationController] | None = None,
    ):
        """
        Args:
            vector_builder: Optional[VectorBuilder]
            compute: Optional[VectorComputationController]
        """
        super().__init__(permitter=permitter)
        self._vector_builder = vector_builder or VectorBuilder()
        self._compute = compute or VectorComputationController()
        
    @property
    def vector_builder(self) -> VectorBuilder:
        return self._vector_builder
    
    @property
    def compute(self) -> VectorComputationController:
        return self._compute
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        """
        Compute the next VectorNode from the current bearing.

        Args:
            request: SpaceProjectorRequest
        Result:
            ComputationResult[VectorNode]
        Raises:
           SpaceProjectorException
        """
        pass