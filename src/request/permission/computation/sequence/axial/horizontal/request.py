# src/request/permission/computation/sequence/axial/horizontal/request.py

"""
Module: request.permission.computation.sequence.axial.horizontal.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import AxialSequencePermissionRequest, HorizontalSequenceRequest


class HorizontalSequencePermissionRequest(
    AxialSequencePermissionRequest[
        HorizontalSequenceRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: HorizontalSequenceRequest

     Provides:

     Super Class:
        AxialSequencePermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: HorizontalSequenceRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: HorizontalSequenceRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant,
        )
        
    @property
    def authorization_applicant(self) -> HorizontalSequenceRequest:
        return cast(
            HorizontalSequenceRequest,
            super().authorization_applicant,
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, HorizontalSequencePermissionRequest):
            return self.id == other.id
        return False