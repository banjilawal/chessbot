# src/request/transaction/computation/vector/distance/request.py

"""
Module: request.transaction.computation.vector.distance.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import Scalar, Vector
from request import VectorComputationRequest


class DistanceRequest(VectorComputationRequest[Scalar]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide distance job details.

     Attributes:
        u: Vector
        v: Vector

     Provides:

     Super Class:
        VectorComputationRequest
     """
    
    _u: Vector
    _v: Vector

    def __init__(
            self,
            id: int,
            u: Vector,
            v: Vector,
    ):
        """
        Args:
            id: int
            u: Vector
            v: Vector
        """
        super().__init__(id)
        self._u = u
        self._v = v

    @property
    def u(self) -> Vector:
        return  self._u
    
    @property
    def v(self) -> Vector:
        return self._v
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, DistanceRequest):
            return self.id == other.id
        return False