# src/request/permission/computation/projection/axis/request.py

"""
Module: request.permission.computation.projection.axis.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import AxisDelta, Vector, VectorNode
from request import AxisProjectionRequest, ProjectionPermissionRequest
from util import IdFactory


class AxisProjectionPermissionRequest(
    ProjectionPermissionRequest[AxisProjectionRequest]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: T

     Provides:

     Super Class:
        ProjectionPermissionRequest
     """
    
    def __init__(
            self,
            id: int, authorization_applicant: AxisProjectionRequest
    ):
        """
        Args:
            id: int
            authorization_applicant: T
        """
        super().__init__(id=id, authorization_applicant=authorization_applicant)
        
    @property
    def applicant(self) -> AxisProjectionRequest:
        return cast(AxisProjectionRequest, super().authorization_applicant)
        
    @classmethod
    def east(
            cls,
            origin: VectorNode,
            delta: Vector = AxisDelta.EAST.vector,
        ) -> AxisProjectionPermissionRequest:
        return AxisProjectionPermissionRequest(
            authorization_applicant=AxisProjectionRequest(
                origin=origin,
                delta=delta,
                id=IdFactory.next_id(class_name="ProjectionRequest")
            ),
            id=IdFactory.next_id(class_name="PermissionRequest")
        )
    
    @classmethod
    def north(
            cls,
            origin: VectorNode,
            delta: Vector = AxisDelta.NORTH.vector,
    ) -> AxisProjectionPermissionRequest:
        return AxisProjectionPermissionRequest(
            authorization_applicant=AxisProjectionRequest(
                origin=origin,
                delta=delta,
                id=IdFactory.next_id(class_name="ProjectionRequest")
            ),
            id=IdFactory.next_id(class_name="PermissionRequest")
        )
    
    @classmethod
    def south(
            cls,
            origin: VectorNode,
            delta: Vector = AxisDelta.SOUTH.vector,
    ) -> AxisProjectionPermissionRequest:
        return AxisProjectionPermissionRequest(
            authorization_applicant=AxisProjectionRequest(
                origin=origin,
                delta=delta,
                id=IdFactory.next_id(class_name="ProjectionRequest")
            ),
            id=IdFactory.next_id(class_name="PermissionRequest")
        )
    
    @classmethod
    def west(
            cls,
            origin: VectorNode,
            delta: Vector = AxisDelta.WEST.vector,
    ) -> AxisProjectionPermissionRequest:
        return AxisProjectionPermissionRequest(
            authorization_applicant=AxisProjectionRequest(
                origin=origin,
                delta=delta,
                id=IdFactory.next_id(class_name="ProjectionRequest")
            ),
            id=IdFactory.next_id(class_name="PermissionRequest")
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AxisProjectionPermissionRequest):
            return self.id == other.id
        return False