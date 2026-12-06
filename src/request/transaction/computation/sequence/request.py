# src/request/transaction/computation/topology/request.py

"""
Module: request.transaction.computation.topology.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar

from domain import Vector, VectorNode
from operation import SpaceProjector
from request import ComputationRequest

T = TypeVar("T", bound="SpaceProjector")

class SequenceRequest(ComputationRequest, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
         id: int
         origin: VectorNode
         step_function: T

     Provides:

     Super Class:
        ComputationRequest
     """
    _terminus: Vector
    _origin: VectorNode
    _step_function: T
    
    def __init__(
            self,
            id: int,
            terminus: Vector,
            origin: VectorNode,
            step_function: T,
    ):
        """
        Args:
            id: int
            terminus: Vector
            origin: VectorNode
            step_function: T
        """
        super().__init__(id)
        self._origin = origin
        self._terminus = terminus
        self._step_function = step_function
        
    @property
    def origin(self) -> VectorNode:
        return self._origin
    
    @property
    def terminus(self) -> Vector:
        return self._terminus
    
    @property
    def step_function(self) -> T:
        return self._step_function
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SequenceRequest):
            return self.id == other.id
        return False