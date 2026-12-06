# src/request/transaction/computation/sequence/axis/east/request.py

"""
Module: request.transaction.computation.sequence.axis.east.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import AxisDestination, Vector, VectorNode
from operation import EastAxisProjector
from request import AxisSequenceRequest
from space import EastAxis


class EastAxisSequenceRequest(
    AxisSequenceRequest[EastAxis]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        origin: VectorNode
        terminus: Vector
        step_function: EastAxisProjector
        
     Provides:

     Super Class:
        AxisSequenceRequest
     """
    
    def __init__(
            self,
            id: int,
            origin: VectorNode,
            terminus: Vector = AxisDestination.EAST.vector,
            step_function: EastAxisProjector = EastAxisProjector()
    ):
        """
        Args:
            id: int
            origin: VectorNode
            terminus: Vector
            step_function: EastAxisProjector
        """
        super().__init__(
            id=id,
            terminus=terminus,
            origin=origin,
            step_function=step_function.permitter,
        )
    
    @property
    def step_function(self) -> EastAxisProjector:
        return cast(EastAxisProjector, super().step_function)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, EastAxisSequenceRequest):
            return self.id == other.id
        return False