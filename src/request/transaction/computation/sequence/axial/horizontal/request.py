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
from space.axial import HorizontalAxial


class HorizontalSequenceRequest(
    AxialSequenceRequest[
        HorizontalAxial
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        space: HorizontalAxial

     Provides:

     Super Class:
        ComputationRequest
     """
    
    def __init__(
            self,
            id: int,
            space: HorizontalAxial,
    ):
        """
        Args:
            id: int
            space: HorizontalAxial
        """
        super().__init__(id, space=space)

    @property
    def space(self) -> HorizontalAxial:
        return cast(HorizontalAxial, super().space)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, HorizontalSequenceRequest):
            return self.id == other.id
        return False