# src/request/permission/computation/topology/traversal/queen/request.py

"""
Module: request.permission.computation.topology.traversal.queen.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import QueenTopologyRequest, TraversalTopologyPermissionRequest

class QueenTopologyPermissionRequest(
    TraversalTopologyPermissionRequest[
        QueenTopologyRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: QueenTopologyRequest

     Provides:

     Super Class:
        TraversalTopologyPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: QueenTopologyRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: QueenTopologyRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant
        )
        
    @property
    def authorization_applicant(self) -> QueenTopologyRequest:
        return cast(QueenTopologyRequest, super().authorization_applicant)

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, QueenTopologyRequest):
            return self.id == other.id
        return False