# src/request/permission/crud/search/node/vector/request.py

"""
Module: request.permission.crud.search.node.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from request import NodeSearchPermissionRequest, VectorNodeSearchRequest


class VectorNodeSearchPermissionRequest(
    NodeSearchPermissionRequest[
        VectorNodeSearchRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides a VectorNodeSearchPermitter with a job.

     Attributes:
         authorization_applicant: : VectorNodeSearchRequest

     Provides:

     Super Class:
        NodeSearchPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: VectorNodeSearchRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: VectorNodeSearchRequest
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )
    
    @property
    def authorization_applicant(self) -> VectorNodeSearchRequest:
        return super().authorization_applicant
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, VectorNodeSearchPermissionRequest):
            return self.id == other.id
        return False