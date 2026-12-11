# src/request/permission/crud/search/model/account/request.py

"""
Module: request.permission.crud.search.model.account.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from request import AccountSearchRequest, ModelSearchPermissionRequest


class AccountSearchPermissionRequest(
    ModelSearchPermissionRequest[
        AccountSearchRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides an AccountSearchAuthorizer with a job.

     Attributes:
         authorization_applicant: : AccountSearchRequest

     Provides:

     Super Class:
        ModelSearchPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: AccountSearchRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: AccountSearchRequest
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )
    
    @property
    def authorization_applicant(self) -> AccountSearchRequest:
        return super().authorization_applicant
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AccountSearchPermissionRequest):
            return self.id == other.id
        return False