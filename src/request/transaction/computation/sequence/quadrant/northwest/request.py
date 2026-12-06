# src/request/transaction/computation/sequence/quadrant/northwest/request.py

"""
Module: request.transaction.computation.sequence.quadrant.northwest.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import QuadrantDestination, Vector, VectorNode
from operation import NorthwestQuadrantProjector
from request import QuadrantSequenceRequest
from space import NorthwestQuadrant


class NorthwestQuadrantSequenceRequest(
    QuadrantSequenceRequest[NorthwestQuadrant]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        origin: VectorNode
        terminus: QuadrantDestination.NORTHWEST.vector
        step_function: NorthwestQuadrantProjector
        
     Provides:

     Super Class:
        QuadrantSequenceRequest
     """
    
    def __init__(
            self,
            id: int,
            origin: VectorNode,
            terminus: Vector = QuadrantDestination.NORTHWEST.vector,
            step_function: NorthwestQuadrantProjector = NorthwestQuadrantProjector()
    ):
        """
        Args:
            id: int
            origin: VectorNode
            terminus: ector = QuadrantDestination.NORTHWEST.vector
            step_function: NorthwestQuadrantProjector
        """
        super().__init__(
            id=id,
            terminus=terminus,
            origin=origin,
            step_function=step_function.permitter,
        )
    
    @property
    def step_function(self) -> NorthwestQuadrantProjector:
        return cast(NorthwestQuadrantProjector, super().step_function)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, NorthwestQuadrantSequenceRequest):
            return self.id == other.id
        return False