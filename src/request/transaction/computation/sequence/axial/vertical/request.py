# src/request/transaction/computation/sequence/axial/vertical/request.py

"""
Module: request.transaction.computation.sequence.axial.vertical.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import AxialSequenceRequest
from space.axial import VerticalAxial


class VerticalSequenceRequest(
    AxialSequenceRequest[
        VerticalAxial
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        space: VerticalAxial

     Provides:

     Super Class:
        ComputationRequest
     """
    
    def __init__(
            self,
            id: int,
            space: VerticalAxial,
    ):
        """
        Args:
            id: int
            space: VerticalAxial
        """
        super().__init__(id, space=space)

    @property
    def space(self) -> VerticalAxial:
        return cast(VerticalAxial, super().space)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, VerticalSequenceRequest):
            return self.id == other.id
        return False