# src/request/transaction/capsule/sequence/capsule.py

"""
Module: request.transaction.capsule.sequence.capsule
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import Vector
from operation import SpaceProjector
from request import RequestCapsule, ProjectionRequestCapsule

class SequenceRequestCapsule(RequestCapsule):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int,
        terminus: Vector
        projection_request: ProjectionRequest
        step_function: SpaceProjector

     Provides:

     Super Class:
        CapsuleRequest
     """
    _terminus: Vector
    _projection_request: ProjectionRequestCapsule
    _step_function: SpaceProjector
    
    def __init__(
            self,
            id: int,
            terminus: Vector,
            projection_request: ProjectionRequestCapsule,
            step_function: SpaceProjector,
    ):
        """
        Args:
            id: int,
            terminus: Vector,
            projection_request: Projection
            step_function: SpaceProjector
        """
        super().__init__(id)
        self._terminus = terminus
        self._projection_request = projection_request
        self._step_function = step_function
    
    @property
    def terminus(self) -> Vector:
        return self._terminus
    
    @property
    def projection_request(self) -> ProjectionRequestCapsule:
        return self._projection_request
    
    @property
    def step_function(self) -> SpaceProjector:
        return self._step_function
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SequenceRequestCapsule):
            return self.id == other.id
        return False