# src/request/transaction/computation/sequence/quadrant/southeast/request.py

"""
Module: request.transaction.computation.sequence.quadrant.southeast.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import QuadrantDestination, QuadrantStepFunction, Vector, VectorNode
from operation import SoutheastQuadrantProjector
from request import QuadrantSequenceRequest
from surface import SoutheastQuadrant


class SoutheastQuadrantSequenceRequest(QuadrantSequenceRequest[SoutheastQuadrant]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        origin: VectorNode
        terminus: Vector
        step_function: SoutheastQuadrantProjector

     Provides:

     Super Class:
        QuadrantSequenceRequest
     """
    
    def __init__(
            self,
            id: int,
            origin: VectorNode,
            terminus: Vector = QuadrantDestination.SOUTHEAST.vector,
            step_function: SoutheastQuadrantProjector = SoutheastQuadrantProjector()
    ):
        """
        Args:
            id: int
            origin: VectorNode
            terminus: Vector
            step_function: SoutheastQuadrantProjector
        """
        super().__init__(id=id, node=node, terminus=terminus, step_function=step_function)
    
    @property
    def step_function(self) -> SoutheastQuadrantProjector:
        return cast(SoutheastQuadrantProjector, super().step_function)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SoutheastQuadrantSequenceRequest):
            return self.id == other.id
        return False