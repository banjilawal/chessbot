# src/request/transaction/crud/search/account/request.py

"""
Module: request.transaction.crud.search.account.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from collection import DataStruct
from domain import  AccountContext
from request import SearchRequest


class AccountSearchRequest(
    SearchRequest[AccountContext]
):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide job details to an AccountSearcher

     Attributes:
         id: int
         context: AccountContext

     Provides:

     Super Class:
        SearchRequest
     """
    
    def __init__(self, id: int, context: AccountContext, collection: DataStruct):
        """
        Args:
            id: int
            context: AccountContext
            collection: Account
        """
        super().__init__(id=id, context=context, collection=collection)
        
    @property
    def context(self) -> AccountContext:
        return cast(AccountContext, super().context)
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AccountSearchRequest):
            return self.id == other.id
        return False