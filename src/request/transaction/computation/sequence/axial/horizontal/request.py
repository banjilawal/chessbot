# src/request/transaction/computation/sequence/axial/horizontal/request.py

"""
Module: request.transaction.computation.sequence.axial.horizontal.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import AxialSequenceRequest
from space.axial import HorizontalAxis


class HorizontalSequenceRequest(
    AxialSequenceRequest[
        HorizontalAxis
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        space: HorizontalAxis

     Provides:

     Super Class:
        ComputationRequest
     """
    
    def __init__(
            self,
            id: int,
            space: HorizontalAxis,
    ):
        """
        Args:
            id: int
            space: HorizontalAxis
        """
        super().__init__(id, space=space)

    @property
    def space(self) -> HorizontalAxis:
        return cast(HorizontalAxis, super().space)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, HorizontalSequenceRequest):
            return self.id == other.id
        return False