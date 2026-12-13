# src/operation/computation/vector/worker.py

"""
Module: operation.computation.vector.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Optional, TypeVar, cast

from artifcat import ComputationResult
from controller import VectorController
from fabrication import VectorBuilder
from operation import Computer
from request import VectorRequestCapsule
from transit import VectorPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="VectorRequestCapsule")


class VectorComputer(Computer[T], ABC, Generic[T]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a ComputationRequest

    Attributes:
        vector_builder: VectorBuilder
        permitter: VectorPermissionDispatcher
        compute: VectorController
        
    Provides:
        -   def execute(request: T) -> ComputationResult

    Super Class:
        Computer
    """
    _vector_builder: VectorBuilder
    _compute: VectorController
    
    def __init__(
            self,
            permitter: VectorPermissionDispatcher,
            vector_builder: Optional[VectorBuilder] | None = None,
            compute: Optional[VectorController] | None = None,
    ):
        """
        Args:
            permitter: VectorPermissionDispatcher
            vector_builder: Optional[VectorBuilder]
            compute: Optional[VectorController]
        """
        super().__init__(permitter=permitter)
        self._vector_builder = vector_builder or VectorBuilder()
        self._compute = compute or VectorController()
    
    @property
    def vector_builder(self) -> VectorBuilder:
        return self._vector_builder
    
    @property
    def compute(self) -> VectorController:
        return self._compute
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        """
        Args:
            request: T
        Result:
            ComputationResult[Vector]
        Raises:
            ComputerException
        """
        pass