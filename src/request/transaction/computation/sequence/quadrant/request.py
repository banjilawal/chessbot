# src/request/transaction/computation/sequence/quadrant/request.py

"""
Module: request.transaction.computation.sequence.quadrant.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Vector
from operation import QuadrantProjector
from request import QuadrantProjectionRequest, SequenceRequest


class QuadrantSequenceRequest(
    SequenceRequest[QuadrantProjectionRequest]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        terminus: Vector
        projection_request: QuadrantProjectionRequest
        step_function: QuadrantProjector

     Provides:

     Super Class:
        SequenceRequest
     """

    def __init__(
            self,
            id: int,
            terminus: Vector,
            projection_request: QuadrantProjectionRequest,
            step_function: Optional[QuadrantProjector] | None = None,
    ):
        """
        Args:
            id: int
            terminus: Vector
            projection_request: QuadrantProjectionRequest
            step_function: Optional[QuadrantProjector]
        """
        super().__init__(
            id=id,
            terminus=terminus,
            projection_request=projection_request,
            step_function=step_function or QuadrantProjector(),
        )
        
    @property
    def projection_request(self) -> QuadrantProjectionRequest:
        return cast(QuadrantProjectionRequest, super().projection_request)
    
    @property
    def step_function(self) -> QuadrantProjector:
        return cast(QuadrantProjector, super().step_function)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, QuadrantSequenceRequest):
            return self.id == other.id
        return False