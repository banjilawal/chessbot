# src/request/permission/crud/insertion/append/vector/request.py

"""
Module: request.permission.crud.insertion.append.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from request import AppendNodePermissionRequest, AppendVectorNodeRequest


class AppendVectorNodePermissionRequest(
    AppendNodePermissionRequest[
        AppendVectorNodeRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides an AppendVectorNodePermitter with job details.

     Attributes:
        authorization_applicant: AppendVectorNodeRequest

     Provides:

     Super Class:
        AppendNodePermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: AppendVectorNodeRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: AppendVectorNodeRequest
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )
    
    @property
    def authorization_applicant(self) -> AppendVectorNodeRequest:
        return super().authorization_applicant
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AppendVectorNodePermissionRequest):
            return self.id == other.id
        return False