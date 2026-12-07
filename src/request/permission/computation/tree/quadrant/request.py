# src/request/permission/computation/tree/quadrant/request.py

"""
Module: request.permission.computation.tree.quadrant.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import QuadrantStepFunction, VectorNode
from request import PermissionRequest, QuadrantTreeRequest
from util import IdFactory


class QuadrantTreePermissionRequest(
    PermissionRequest[QuadrantTreeRequest]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: QuadrantTreeRequest

     Provides:

     Super Class:
        TreePermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: QuadrantTreeRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: QuadrantTreeRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant
        )
        
    @property
    def authorization_applicant(self) -> QuadrantTreeRequest:
        return super().authorization_applicant
    
    @classmethod
    def northeast(cls, origin: VectorNode) -> QuadrantTreePermissionRequest:
        return QuadrantTreePermissionRequest(
            id=IdFactory.next_id(class_name="PermissionRequest"),
            authorization_applicant=QuadrantTreeRequest(
                origin=origin,
                slope=QuadrantStepFunction.SOUTHEAST.slope,
                x_step=QuadrantStepFunction.SOUTHEAST.x_step,
                id=IdFactory.next_id(class_name="TreeRequest"),
            )
        )
    
    @classmethod
    def northwest(cls, origin: VectorNode) -> QuadrantTreePermissionRequest:
        return QuadrantTreePermissionRequest(
            id=IdFactory.next_id(class_name="PermissionRequest"),
            authorization_applicant=QuadrantTreeRequest(
                origin=origin,
                slope=QuadrantStepFunction.NORTHWEST.slope,
                x_step=QuadrantStepFunction.NORTHWEST.x_step,
                id=IdFactory.next_id(class_name="TreeRequest"),
            )
        )
        
    @classmethod
    def southeast(cls, origin: VectorNode) -> QuadrantTreePermissionRequest:
        return QuadrantTreePermissionRequest(
            id=IdFactory.next_id(class_name="PermissionRequest"),
            authorization_applicant=QuadrantTreeRequest(
                origin=origin,
                slope=QuadrantStepFunction.SOUTHEAST.slope,
                x_step=QuadrantStepFunction.SOUTHEAST.x_step,
                id=IdFactory.next_id(class_name="TreeRequest")
            )
        )
        
    @classmethod
    def southwest(cls, origin: VectorNode) -> QuadrantTreePermissionRequest:
        return QuadrantTreePermissionRequest(
            id=IdFactory.next_id(class_name="PermissionRequest"),
            authorization_applicant=QuadrantTreeRequest(
                origin=origin,
                slope=QuadrantStepFunction.SOUTHWEST.slope,
                x_step=QuadrantStepFunction.SOUTHWEST.x_step,
                id=IdFactory.next_id(class_name="TreeRequest")
            )
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, QuadrantTreePermissionRequest):
            return self.id == other.id
        return False