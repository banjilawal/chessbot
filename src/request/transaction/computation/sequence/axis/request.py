# src/request/transaction/computation/sequence/axis/request.py

"""
Module: request.transaction.computation.sequence.axis.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Vector
from operation import AxisProjector
from request import AxisProjectionRequest, SequenceRequest


class AxisSequenceRequest(
    SequenceRequest[AxisProjectionRequest]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        terminus: Vector
        projection_request: AxisProjectionRequest
        step_function: AxisProjector

     Provides:

     Super Class:
        SequenceRequest
     """

    def __init__(
            self,
            id: int,
            terminus: Vector,
            projection_request: AxisProjectionRequest,
            step_function: Optional[AxisProjector] | None = None,
    ):
        """
        Args:
            id: int
            terminus: Vector
            projection_request: AxisProjectionRequest
            step_function: Optional[AxisProjector]
        """
        super().__init__(
            id=id,
            terminus=terminus,
            projection_request=projection_request,
            step_function=step_function or AxisProjector(),
        )
    
    @property
    def projection_request(self) -> AxisProjectionRequest:
        return cast(AxisProjectionRequest, super().projection_request)
        
    @property
    def step_function(self) -> AxisProjector:
        return cast(AxisProjector, super().step_function)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AxisSequenceRequest):
            return self.id == other.id
        return False