# src/request/permission/computation/sequence/request.py

"""
Module: request.permission.computation.sequence.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from request import ComputationPermissionRequest, SequenceRequest


class SequencePermissionRequest(
    ComputationPermissionRequest[
        SequenceRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: SequenceRequest

     Provides:

     Super Class:
        ComputationPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: SequenceRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: SequenceRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant,
        )
        
    @property
    def authorization_applicant(self) -> SequenceRequest:
        return super().authorization_applicant

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, SequencePermissionRequest):
            return self.id == other.id
        return False