# src/request/permission/computation/sequence/diagonal/northwest/request.py

"""
Module: request.permission.computation.sequence.diagonal.northwest.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import DiagonalSequencePermissionRequest, NorthwestSequenceRequest


class NorthwestSequencePermissionRequest(
    DiagonalSequencePermissionRequest[
        NorthwestSequenceRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: NorthwestSequenceRequest

     Provides:

     Super Class:
        DiagonalSequencePermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: NorthwestSequenceRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: NorthwestSequenceRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant,
        )
        
    @property
    def authorization_applicant(self) -> NorthwestSequenceRequest:
        return cast(
            NorthwestSequenceRequest,
            super().authorization_applicant,
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, NorthwestSequencePermissionRequest):
            return self.id == other.id
        return False