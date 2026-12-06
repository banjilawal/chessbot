# src/request/transaction/computation/sequence/axis/north/request.py

"""
Module: request.transaction.computation.sequence.axis.north.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import AxisDestination, Vector, VectorNode
from operation import NorthAxisProjector
from request import AxisSequenceRequest
from space import NorthAxis


class NorthAxisSequenceRequest(
    AxisSequenceRequest[NorthAxis]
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
        step_function: NorthAxisProjector
        
     Provides:

     Super Class:
        AxisSequenceRequest
     """
    
    def __init__(
            self,
            id: int,
            origin: VectorNode,
            terminus: Vector = AxisDestination.NORTH.vector,
            step_function: NorthAxisProjector = NorthAxisProjector()
    ):
        """
        Args:
            id: int
            origin: VectorNode
            terminus: Vector
            step_function: NorthAxisProjector
        """
        super().__init__(
            id=id,
            terminus=terminus,
            origin=origin,
            step_function=step_function.permitter,
        )
    
    @property
    def step_function(self) -> NorthAxisProjector:
        return cast(NorthAxisProjector, super().step_function)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, NorthAxisSequenceRequest):
            return self.id == other.id
        return False