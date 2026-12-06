# src/request/transaction/computation/topology/request.py

"""
Module: request.transaction.computation.topology.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar

from domain import Vector
from operation import SpaceProjector
from request import ComputationRequest, ProjectionRequest

T = TypeVar("T", bound="ProjectionRequest")

class SequenceRequest(ComputationRequest, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int,
        terminus: Vector
        projection_request: T
        step_function: SpaceProjector[T]

     Provides:

     Super Class:
        ComputationRequest
     """
    _terminus: Vector
    _projection_request: T
    _step_function: SpaceProjector[T]
    
    def __init__(
            self,
            id: int,
            terminus: Vector,
            projection_request: T,
            step_function: SpaceProjector[T],
    ):
        """
        Args:
            id: int,
            terminus: Vector,
            projection_request: T,
            step_function: SpaceProjector[T]
        """
        super().__init__(id)
        self._terminus = terminus
        self._projection_request = projection_request
        self._step_function = step_function
    
    @property
    def terminus(self) -> Vector:
        return self._terminus
    
    @property
    def projection_request(self) -> T:
        return self._projection_request
    
    @property
    def step_function(self) -> SpaceProjector[T]:
        return self._step_function
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SequenceRequest):
            return self.id == other.id
        return False