# src/request/permission/crud/search/chain/request.py

"""
Module: request.permission.crud.search.chain.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar, cast

from request import SearchRequest, SearchPermissionRequest

T = TypeVar("T", bound="SearchRequest")


class SearchPermissionRequest(
    SearchPermissionRequest[T], ABC, Generic[T]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides a SearchPermitter with job details.

     Attributes:
         id: int
         authorization_applicant: : T

     Provides:

     Super Class:
        SearchPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: T,
    ):
        """
        Args:
            id: int
            authorization_applicant: T
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SearchPermissionRequest):
            return self.id == other.id
        return False