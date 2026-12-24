# src/request/transaction/computation/sequence/diagonal/northwest/request.py

"""
Module: request.transaction.computation.sequence.diagonal.northwest.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import DiagonalSequenceRequest
from space import NorthwestDiagonal


class NorthwestSequenceRequest(
    DiagonalSequenceRequest[
        NorthwestDiagonal
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        space: NorthwestDiagonal

     Provides:

     Super Class:
        ComputationRequest
     """
    
    def __init__(
            self,
            id: int,
            space: NorthwestDiagonal,
    ):
        """
        Args:
            id: int
            space: NorthwestDiagonal
        """
        super().__init__(id, space=space)

    @property
    def space(self) -> NorthwestDiagonal:
        return cast(NorthwestDiagonal, super().space)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, NorthwestSequenceRequest):
            return self.id == other.id
        return False