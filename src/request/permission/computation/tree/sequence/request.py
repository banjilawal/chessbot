# src/request/permission/computation/tree/sequence/request.py

"""
Module: request.permission.computation.tree.sequence.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from request import SequenceTreeRequest, TreePermissionRequest

class SequenceTreePermissionRequest(
    TreePermissionRequest[
        SequenceTreeRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: SequenceTreeRequest

     Provides:

     Super Class:
        TreePermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: SequenceTreeRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: SequenceTreeRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant
        )
        
    @property
    def authorization_applicant(self) -> SequenceTreeRequest:
        return super().authorization_applicant

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SequenceTreePermissionRequest):
            return self.id == other.id
        return False