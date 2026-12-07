# src/request/transaction/computation/tree/request.py

"""
Module: request.transaction.computation.tree.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import VectorNode
from request import ComputationRequest

T = TypeVar("T")

class TreeRequest(ComputationRequest[T], ABC, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        root: VectorNode
        
     Provides:

     Super Class:
        ComputationRequest
     """
    _root: VectorNode
    
    def __init__(self, id:int, root: VectorNode):
        """
        Args:
            id: int
            root: VectorNode
        """
        super().__init__(id=id)
        self._root = root
        
    @property
    def root(self) -> VectorNode:
        return self._root
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, TreeRequest):
            return self.id == other.id
        return False