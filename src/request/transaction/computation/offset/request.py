# src/request/transaction/computation/offset/request.py

"""
Module: request.transaction.computation.offset.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from collection import VectorBasis
from domain import Vector
from request import ComputationRequest


class BatchOffsetRequest(ComputationRequest[VectorBasis]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        basis: VectorBasis
        
     Provides:

     Super Class:
        ComputationRequest
     """
    _basis: VectorBasis
    
    def __init__(
            self,
            id: int,
            origin: Vector,
            basis: VectorBasis,
    ):
        """
        Args:
            id: int
            origin: Vector
            basis: VectorBasis
        """
        super().__init__(id=id)
        self._origin = origin
        self._basis = basis
        
    @property
    def origin(self) -> Vector:
        return self._origin
        
    @property
    def basis(self) -> VectorBasis:
        return self._basis
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, BatchOffsetRequest):
            return self.id == other.id
        return False