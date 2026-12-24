# src/request/transaction/computation/sequence/diagonal/northeast/request.py

"""
Module: request.transaction.computation.sequence.diagonal.northeast.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import DiagonalSequenceRequest
from space import NortheastDiagonal


class NortheastSequenceRequest(
    DiagonalSequenceRequest[
        NortheastDiagonal
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        space: NortheastDiagonal

     Provides:

     Super Class:
        ComputationRequest
     """
    
    def __init__(
            self,
            id: int,
            space: NortheastDiagonal,
    ):
        """
        Args:
            id: int
            space: NortheastDiagonal
        """
        super().__init__(id, space=space)

    @property
    def space(self) -> NortheastDiagonal:
        return cast(NortheastDiagonal, super().space)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, NortheastSequenceRequest):
            return self.id == other.id
        return False