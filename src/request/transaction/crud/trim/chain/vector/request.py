# src/request/transaction/crud/trim/chain/vector/request.py

"""
Module: request.transaction.crud.trim.chain.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from collection import VectorNodeChain
from domain import VectorContext
from request import ChainTrimRequest


class VectorNodeChainTrimRequest(
    ChainTrimRequest[
        VectorNodeChain
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide job details to a VectorNodeChainer

     Attributes:
        id: int
        collection: VectorNodeChain
        context: VectorContext

     Provides:

     Super Class:
        ChainTrimRequest
     """
    
    def __init__(
            self,
            id: int,
            collection: VectorNodeChain,
            context: VectorContext,
    ):
        """
        Args:
            id: int
            collection: VectorNodeChain
            context: VectorContext
        """
        super().__init__(id=id, collection=collection, context=context)
    
    @property
    def collection(self) -> VectorNodeChain:
        return cast(VectorNodeChain, super().collection)
        
    @property
    def context(self) -> VectorContext:
        return cast(VectorContext, super().context)
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, VectorNodeChainTrimRequest):
            return self.id == other.id
        return False