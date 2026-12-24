# src/request/permission/computation/topology/traversal/bishop/request.py

"""
Module: request.permission.computation.topology.traversal.bishop.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import BishopTopologyRequest, TraversalTopologyPermissionRequest

class BishopTopologyPermissionRequest(
    TraversalTopologyPermissionRequest[
        BishopTopologyRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: BishopTopologyRequest

     Provides:

     Super Class:
        TraversalTopologyPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: BishopTopologyRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: BishopTopologyRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant
        )
        
    @property
    def authorization_applicant(self) -> BishopTopologyRequest:
        return cast(BishopTopologyRequest, super().authorization_applicant)

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, BishopTopologyRequest):
            return self.id == other.id
        return False