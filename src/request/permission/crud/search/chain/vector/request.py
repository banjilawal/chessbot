# src/request/permission/crud/search/chain/vector/request.py

"""
Module: request.permission.crud.search.chain.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from request import SearchPermissionRequest, VectorSearchRequest


class VectorSearchPermissionRequest(
    SearchPermissionRequest[
        VectorSearchRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides a VectorSearchPermitter with a job.

     Attributes:
         authorization_applicant: : VectorSearchRequest

     Provides:

     Super Class:
        SearchPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: VectorSearchRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: VectorSearchRequest
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )
    
    @property
    def authorization_applicant(self) -> VectorSearchRequest:
        return super().authorization_applicant
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, VectorSearchPermissionRequest):
            return self.id == other.id
        return False