# src/repo/model/account/repo.py

"""
Module: repo.model.account.repo
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from collection import AccountStack
from domain import Account
from microservice import AccountInsertionMicroservice, AccountSearchMicroservice
from repo import ModelRepo


class AccountRepo(ModelRepo[Account]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  AccountStack wrapper which provides Insertion and Search services.

    Attributes:
        data: AccountStack
        searcher: AccountSearchMicroservice
        inserter: AccountInsertionMicroservice

    Provides:

    Super Class:
        ModelRepo
    """
    
    def __init__(
            self,
            data_struct: Optional[AccountStack] | None = None,
            searcher: Optional[AccountSearchMicroservice] | None = None,
            inserter: Optional[AccountInsertionMicroservice] | None = None,
    ):
        """
        Args:
            data_struct: Optional[AccountStack]
            searcher: Optional[AccountSearchMicroservice]
            inserter: Optional[AccountInsertionMicroservice]
        """
        super().__init__(
            data_struct=data_struct or AccountStack(),
            searcher=searcher or AccountSearchMicroservice(),
            inserter=inserter or AccountInsertionMicroservice(),
        )
        
    @property
    def data_struct(self) -> AccountStack:
        return cast(AccountStack, super().data_struct)
    
    @property
    def searcher(self) -> AccountSearchMicroservice:
        return cast(AccountSearchMicroservice, super().searcher)
    
    @property
    def inserter(self) -> AccountInsertionMicroservice:
        return cast(AccountInsertionMicroservice, super().inserter)
    