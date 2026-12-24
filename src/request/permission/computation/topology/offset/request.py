# src/request/permission/computation/topology/offset/request.py

"""
Module: request.permission.computation.topology.offset.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from collection import VectorBasis
from domain import Offset, VectorNode
from request import ComputationPermissionRequest, OffsetTopologyRequest
from util import IdFactory


class OffsetTopologyPermissionRequest(
    ComputationPermissionRequest[
        OffsetTopologyRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: OffsetTopologyRequest

     Provides:

     Super Class:
        ComputationPermissionRequest
     """
    
    def __init__(
            self,
            id: int, 
            authorization_applicant: OffsetTopologyRequest
    ):
        """
        Args:
            id: int
            authorization_applicant: OffsetTopologyRequest
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )
        
    @property
    def applicant(self) -> OffsetTopologyRequest:
        return super().authorization_applicant
        
    @classmethod
    def king(
            cls,
            root: VectorNode,
            offsets: VectorBasis = Offset.KING.basis,
        ) -> OffsetTopologyPermissionRequest:
        return OffsetTopologyPermissionRequest(
            authorization_applicant=OffsetTopologyRequest(
                root=root,
                basis=offsets,
                id=IdFactory.next_id(class_name="TopologyRequest")
            ),
            id=IdFactory.next_id(class_name="PermissionRequest")
        )
    
    @classmethod
    def knight(
            cls,
            root: VectorNode,
            offsets: VectorBasis = Offset.KNIGHT.basis,
    ) -> OffsetTopologyPermissionRequest:
        return OffsetTopologyPermissionRequest(
            authorization_applicant=OffsetTopologyRequest(
                root=root,
                basis=offsets,
                id=IdFactory.next_id(class_name="TopologyRequest")
            ),
            id=IdFactory.next_id(class_name="PermissionRequest")
        )
    
    @classmethod
    def developed_pawn(
            cls,
            root: VectorNode,
            offsets: VectorBasis = Offset.developed_pawn_basis(),
    ) -> OffsetTopologyPermissionRequest:
        return OffsetTopologyPermissionRequest(
            authorization_applicant=OffsetTopologyRequest(
                root=root,
                basis=offsets,
                id=IdFactory.next_id(class_name="TopologyRequest")
            ),
            id=IdFactory.next_id(class_name="PermissionRequest")
        )
    
    @classmethod
    def opening_pawn(
            cls,
            root: VectorNode,
            offsets: VectorBasis = Offset.opening_pawn_basis(),
    ) -> OffsetTopologyPermissionRequest:
        return OffsetTopologyPermissionRequest(
            authorization_applicant=OffsetTopologyRequest(
                root=root,
                basis=offsets,
                id=IdFactory.next_id(class_name="TopologyRequest")
            ),
            id=IdFactory.next_id(class_name="PermissionRequest")
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, OffsetTopologyPermissionRequest):
            return self.id == other.id
        return False