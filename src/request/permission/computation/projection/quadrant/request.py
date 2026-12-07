# src/request/permission/computation/projection/quadrant/request.py

"""
Module: request.permission.computation.projection.quadrant.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import QuadrantStepFunction, VectorNode
from request import PermissionRequest, QuadrantProjectionRequest
from util import IdFactory


class QuadrantProjectionPermissionRequest(
    PermissionRequest[QuadrantProjectionRequest]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: QuadrantProjectionRequest

     Provides:

     Super Class:
        ProjectionPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: QuadrantProjectionRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: QuadrantProjectionRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant
        )
        
    @property
    def authorization_applicant(self) -> QuadrantProjectionRequest:
        return cast(QuadrantProjectionRequest, super().authorization_applicant)
    
    @classmethod
    def northeast(cls, origin: VectorNode) -> QuadrantProjectionPermissionRequest:
        return QuadrantProjectionPermissionRequest(
            id=IdFactory.next_id(class_name="PermissionRequest"),
            authorization_applicant=QuadrantProjectionRequest(
                origin=origin,
                slope=QuadrantStepFunction.SOUTHEAST.slope,
                x_step=QuadrantStepFunction.SOUTHEAST.x_step,
                id=IdFactory.next_id(class_name="ProjectionRequest"),
            )
        )
    
    @classmethod
    def northwest(cls, origin: VectorNode) -> QuadrantProjectionPermissionRequest:
        return QuadrantProjectionPermissionRequest(
            id=IdFactory.next_id(class_name="PermissionRequest"),
            authorization_applicant=QuadrantProjectionRequest(
                origin=origin,
                slope=QuadrantStepFunction.NORTHWEST.slope,
                x_step=QuadrantStepFunction.NORTHWEST.x_step,
                id=IdFactory.next_id(class_name="ProjectionRequest"),
            )
        )
        
    @classmethod
    def southeast(cls, origin: VectorNode) -> QuadrantProjectionPermissionRequest:
        return QuadrantProjectionPermissionRequest(
            id=IdFactory.next_id(class_name="PermissionRequest"),
            authorization_applicant=QuadrantProjectionRequest(
                origin=origin,
                slope=QuadrantStepFunction.SOUTHEAST.slope,
                x_step=QuadrantStepFunction.SOUTHEAST.x_step,
                id=IdFactory.next_id(class_name="ProjectionRequest")
            )
        )
        
    @classmethod
    def southwest(cls, origin: VectorNode) -> QuadrantProjectionPermissionRequest:
        return QuadrantProjectionPermissionRequest(
            id=IdFactory.next_id(class_name="PermissionRequest"),
            authorization_applicant=QuadrantProjectionRequest(
                origin=origin,
                slope=QuadrantStepFunction.SOUTHWEST.slope,
                x_step=QuadrantStepFunction.SOUTHWEST.x_step,
                id=IdFactory.next_id(class_name="ProjectionRequest")
            )
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, QuadrantProjectionPermissionRequest):
            return self.id == other.id
        return False