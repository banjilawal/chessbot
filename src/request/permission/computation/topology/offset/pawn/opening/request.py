# src/request/permission/computation/topology/offset/pawn/opening/request.py

"""
Module: request.permission.computation.topology.offset.pawn.opening.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import OpeningTopologyRequest, PawnTopologyPermissionRequest


class OpeningTopologyPermissionRequest(
    PawnTopologyPermissionRequest[
        OpeningTopologyRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: OpeningTopologyRequest

     Provides:

     Super Class:
        PawnTopologyPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: OpeningTopologyRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: OpeningPawnTopologyRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant
        )
        
    @property
    def authorization_applicant(self) -> OpeningTopologyRequest:
        return cast(OpeningTopologyRequest, super().authorization_applicant)

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, OpeningTopologyRequest):
            return self.id == other.id
        return False