# src/request/transaction/computation/tree/offset/request.py

"""
Module: request.transaction.computation.tree.offset.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from collection import VectorBasis
from domain import Vector
from request import TreeRequest


class BatchOffsetRequest(TreeRequest[VectorBasis]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        basis: VectorBasis
        
     Provides:

     Super Class:
        TreeRequest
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
        super().__init__(id=id, origin=origin)
        self._basis = basis
        
    @property
    def basis(self) -> VectorBasis:
        return self._basis
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, BatchOffsetRequest):
            return self.id == other.id
        return False