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
from space.diagonal import NortheastAxial


class NortheastSequenceRequest(
    DiagonalSequenceRequest[
        NortheastAxial
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        space: NortheastAxial

     Provides:

     Super Class:
        ComputationRequest
     """
    
    def __init__(
            self,
            id: int,
            space: NortheastAxial,
    ):
        """
        Args:
            id: int
            space: NortheastAxial
        """
        super().__init__(id, space=space)

    @property
    def space(self) -> NortheastAxial:
        return cast(NortheastAxial, super().space)
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, NortheastSequenceRequest):
            return self.id == other.id
        return False