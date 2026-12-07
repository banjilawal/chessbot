# src/request/transaction/computation/tree/offset/request.py

"""
Module: request.transaction.computation.tree.offset.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar

from collection import VectorBasis
from domain import VectorNode
from request import TreeRequest

T = TypeVar("T", bound="VectorBasis")


class OffsetTreeRequest(TreeRequest[VectorBasis]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        offsets: VectorBasis
        
     Provides:

     Super Class:
        TreeRequest
     """
    _offsets: VectorBasis
    
    def __init__(
            self,
            id: int,
            root: VectorNode,
            offsets: VectorBasis,
    ):
        """
        Args:
            id: int
            root: VectorNode
            offset: VectorBasis
        """
        super().__init__(id=id, root=root)
        self._offsets= offsets
        
    @property
    def offsets(self) -> VectorBasis:
        return self._offsets
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, OffsetTreeRequest):
            return self.id == other.id
        return False