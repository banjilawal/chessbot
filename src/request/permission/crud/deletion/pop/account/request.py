# src/request/permission/crud/deletion/pop/vector/request.py

"""
Module: request.permission.crud.deletion.pop.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from request import ModelPopPermissionRequest, AccountPopRequest


class AccountPopPermissionRequest(
    ModelPopPermissionRequest[AccountPopRequest]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides a AccountPopPermitter with job details.

     Attributes:
         authorization_applicant: : AccountPopRequest

     Provides:

     Super Class:
        AccountPopPermissionRequest
     """
    
    def __init__(self, id: int, authorization_applicant: AccountPopRequest):
        """
        Args:
            id: int
            authorization_applicant: AccountPopRequest
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )
        
    @property
    def authorization_applicant(self) -> AccountPopRequest:
        return super().authorization_applicant