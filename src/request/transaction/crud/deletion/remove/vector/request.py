# src/request/transaction/crud/deletion/remove/vector/request.py

"""
Module: request.transaction.crud.deletion.remove.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from collection import VectorNodeChain
from domain import VectorNode, VectorNodeContext
from request import RemoveNodeRequest


class RemoveVectorNodeRequest(RemoveNodeRequest[VectorNode]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide job details to a VectorNodeRemoveer

     Attributes:
         id: int
         context: VectorNodeContext
         collection: VectorChain

     Provides:

     Super Class:
        RemoveNodeRequest
     """
    
    def __init__(self, id: int, context: VectorNodeContext, collection: VectorNodeChain):
        """
        Args:
            id: int
            context: VectorNodeContext
            collection: VectorChain
        """
        super().__init__(id=id, context=context, collection=collection)
        
    @property
    def context(self) -> VectorNodeContext:
        return cast(VectorNodeContext, super().context)
    
    @property
    def collection(self) -> VectorNodeChain:
        return cast(VectorNodeChain, super().collection)
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, RemoveVectorNodeRequest):
            return self.id == other.id
        return False