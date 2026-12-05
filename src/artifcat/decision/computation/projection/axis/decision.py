# src/artifact/decision/computation/projection/axis/decision.py

"""
Module: artfifact.decision.computation.projection.axis.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import Permission, ProjectionDecision
from request import AxisProjectionPermissionRequest, AxisProjectionRequest


class AxisProjectionDecision(
    ProjectionDecision[AxisProjectionPermissionRequest, AxisProjectionRequest]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        permission: Permission
        exception: Optional[Exception]
        transaction_request: Optional[AxisProjectionRequest]
        permission_request: Optional[AxisProjectionPermissionRequest]
        
    Provides:

    Super Class:
        ProjectionComputationDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[AxisProjectionRequest] | None = None,
            permission_request: Optional[AxisProjectionPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[AxisProjectionRequest]
            permission_request: Optional[AxisProjectionPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[AxisProjectionRequest]:
        return cast(AxisProjectionRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[AxisProjectionPermissionRequest]:
        return cast(AxisProjectionPermissionRequest, super().permission_request)