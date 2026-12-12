# src/request/transaction/crud/search/vector/request.py

"""
Module: request.transaction.crud.search.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from collection import DataStruct
from domain import VectorContext
from request import SearchRequest


class VectorSearchRequest(SearchRequest[VectorContext]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide job details to an VectorSearcher

     Attributes:
         id: int
         context: VectorContext
         collection: VectorNodeChain

     Provides:

     Super Class:
        SearchRequest
     """
    
    def __init__(self, id: int, context: VectorContext, collection: DataStruct):
        """
        Args:
            id: int
            context: VectorContext
            collection: VectorNodeChain
        """
        super().__init__(id=id, context=context, collection=collection)
        
    @property
    def context(self) -> VectorContext:
        return cast(VectorContext, super().context)
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, VectorSearchRequest):
            return self.id == other.id
        return False