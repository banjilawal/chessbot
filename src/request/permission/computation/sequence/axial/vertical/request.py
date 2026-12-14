# src/request/permission/computation/sequence/axial/vertical/request.py

"""
Module: request.permission.computation.sequence.axial.vertical.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import AxialSequencePermissionRequest, VerticalSequenceRequest


class VerticalSequencePermissionRequest(
    AxialSequencePermissionRequest[
        VerticalSequenceRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: VerticalSequenceRequest

     Provides:

     Super Class:
        AxialSequencePermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: VerticalSequenceRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: VerticalSequenceRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant,
        )
        
    @property
    def authorization_applicant(self) -> VerticalSequenceRequest:
        return cast(
            VerticalSequenceRequest,
            super().authorization_applicant,
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, VerticalSequencePermissionRequest):
            return self.id == other.id
        return False