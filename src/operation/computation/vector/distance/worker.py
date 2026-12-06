# src/operation/computation/vector/distance/worker.py

"""
Module: operation.computation.vector.distance.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, TypeVar, cast

from artifcat import ComputationResult
from fabrication import ScalarBuilder
from operation import VectorComputer
from request import DistanceRequest
from transit import DistancePermissionDispatcher

from util import LoggingLevelRouter

T = TypeVar("T", bound="DistanceRequest")


class DistanceComputer(VectorComputer[T], ABC, Generic[T]):
    """
    Role:
        -   Computation

    Responsibilities:
        1.  Compute the distance between two vectors.

    Attributes:
        scalar_builder: ScalarBuilder
        permitter: DistancePermissionDispatcher
            
    Provides:
        -   def execute(self, request: T) -> ComputationResult

    Super Class:
        VectorComputer
    """
    _scalar_builder: ScalarBuilder
    
    def __init__(
            self,
            scalar_builder: Optional[ScalarBuilder] | None = None,
            permitter: Optional[DistancePermissionDispatcher] | None = None,
    ):
        """
        Args:
            scalar_builder: Optional[ScalarBuilder]
            permitter: Optional[DistancePermissionDispatcher]
        """
        super().__init__(permitter=permitter or DistancePermissionDispatcher())
        self._scalar_builder = scalar_builder or ScalarBuilder()
        
    @property
    def scalar_builder(self) -> ScalarBuilder:
        return self._scalar_builder
        
    @property
    def permitter(self) -> DistancePermissionDispatcher:
        return cast(DistancePermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        """
        Calculate the distance between two vectors.

        Args:
            request: T
        Result:
            ComputationResult[Scalar]
        Raises:
           DistanceComputerException
        """
        pass

        