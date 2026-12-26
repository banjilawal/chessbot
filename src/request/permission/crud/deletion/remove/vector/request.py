# src/request/permission/crud/deletion/remove/vector/request.py

"""
Module: request.permission.crud.deletion.remove.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from request import NodeRemovalPermissionRequest, VectorNodeRemovalRequest


class VectorNodeRemovalPermissionRequest(
    NodeRemovalPermissionRequest[VectorNodeRemovalRequest]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides a RemoveVectorNodePermitter with job details.

     Attributes:
         authorization_applicant: : RemoveVectorNodeRequest

     Provides:

     Super Class:
        NodeRemovalPermissionRequest
     """
    
    def __init__(self, id: int, authorization_applicant: VectorNodeRemovalRequest):
        """
        Args:
            id: int
            authorization_applicant: RemoveVectorNodeRequest
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )
        
    @property
    def authorization_applicant(self) -> VectorNodeRemovalRequest:
        return super().authorization_applicant