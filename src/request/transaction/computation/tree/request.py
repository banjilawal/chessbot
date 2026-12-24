# src/request/transaction/computation/tree/request.py

"""
Module: request.transaction.computation.tree.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from typing import Generic, TypeVar

from domain import Vector, VectorNode
from request import ComputationRequest

T = TypeVar("T")

class TreeRequest(ComputationRequest[T], Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        origin: Vector
        
     Provides:

     Super Class:
        ComputationRequest
     """
    _origin: Vector
    
    def __init__(self, id:int, origin: Vector):
        """
        Args:
            id: int
            origin: VectorNode
        """
        super().__init__(id=id)
        self._origin = origin
        
    @property
    def origin(self) -> Vector:
        return self._origin
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, TreeRequest):
            return self.id == other.id
        return False