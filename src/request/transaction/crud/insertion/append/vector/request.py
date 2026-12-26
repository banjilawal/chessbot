# src/request/transaction/crud/insertion/append/vector/request.py

"""
Module: request.transaction.crud.insertion.append.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from collection import VectorNodeChain
from domain import VectorNode
from request import NodeAppendRequest


class AppendVectorNodeRequest(
    NodeAppendRequest[VectorNode]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide job details to a VectorNodeAppender

     Attributes:
         id: int
         item: VectorNode
         collection: VectorNodeChain
         offset: int

     Provides:

     Super Class:
        NodeAppendRequest
     """
    
    def __init__(
            self,
            id: int,
            item: VectorNode,
            collection: VectorNodeChain,
            offset: Optional[int] | None = None,
    ):
        """
        Args:
            id: int
            item: VectorNode
            collection: VectorNodeChain
            offset: Optional[int]
        """
        super().__init__(id=id, item=item, collection=collection, offset=offset)
        
    @property
    def item(self) -> VectorNode:
        return cast(VectorNode, super().item)
    
    @property
    def collection(self) -> VectorNodeChain:
        return cast(VectorNodeChain, super().collection)
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AppendVectorNodeRequest):
            return self.id == other.id
        return False