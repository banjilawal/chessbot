# src/request/permission/computation/sequence/diagonal/northeast/request.py

"""
Module: request.permission.computation.sequence.diagonal.northeast.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import DiagonalSequencePermissionRequest, NortheastSequenceRequest


class NortheastSequencePermissionRequest(
    DiagonalSequencePermissionRequest[
        NortheastSequenceRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: NortheastSequenceRequest

     Provides:

     Super Class:
        DiagonalSequencePermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: NortheastSequenceRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: NortheastSequenceRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant,
        )
        
    @property
    def authorization_applicant(self) -> NortheastSequenceRequest:
        return cast(
            NortheastSequenceRequest,
            super().authorization_applicant,
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, NortheastSequencePermissionRequest):
            return self.id == other.id
        return False