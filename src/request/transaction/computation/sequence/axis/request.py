# src/request/transaction/computation/sequence/request.py

"""
Module: request.transaction.computation.sequence.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, TypeVar, cast

from domain import Vector, VectorNode
from operation import AxisProjector
from request import SequenceRequest

T = TypeVar("T", bound="AxisProjector")

class AxisSequenceRequest(SequenceRequest[T], Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:

     Provides:

     Super Class:
        SequenceRequest
     """

    
    def __init__(
            self,
            id: int,
            terminus: Vector,
            origin: VectorNode,
            step_function: T,
    ):
        """
        Args:
            id: int
            terminus: Vector
            origin: VectorNode
            step_function: T
        """
        super().__init__(
            id=id,
            terminus=terminus,
            origin=origin,
            step_function=step_function.permitter,
        )

    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AxisSequenceRequest):
            return self.id == other.id
        return False