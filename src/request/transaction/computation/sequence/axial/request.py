# src/request/transaction/computation/sequence/axial/request.py

"""
Module: request.transaction.computation.sequence.axial.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from request import SequenceRequest
from space.axial import AxialSpace

T = TypeVar("T", bound="AxialSpace")

class AxialSequenceRequest(SequenceRequest[T], ABC, Generic[T]):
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
        ComputationRequest
     """
    _space: T
    
    def __init__(
            self,
            id: int,
            space: T,
    ):
        """
        Args:
            id: int,
            space T
        """
        super().__init__(id)
        self._space = space
    
    @property
    def space(self) ->T:
        return
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SequenceRequest):
            return self.id == other.id
        return False