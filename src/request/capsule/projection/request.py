# src/request/transaction/capsule/projection/capsule.py

"""
Module: request.transaction.capsule.projection.capsule
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar

from domain import VectorNode
from request import RequestCapsule
from space import Space

T = TypeVar("T", bound="Space")


class ProjectionRequestCapsule(RequestCapsule[T], Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
         id: int
         orgin: VectorNode

     Provides:

     Super Class:
        CapsuleRequest
     """
    _origin: VectorNode
    
    def __init__(self, id: int, origin: VectorNode):
        """
        Args:
            id: int
        """
        super().__init__(id)
        self._origin = origin
        
        
    @property
    def origin(self) -> VectorNode:
        return self._origin
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, ProjectionRequestCapsule):
            return self.id == other.id
        return False