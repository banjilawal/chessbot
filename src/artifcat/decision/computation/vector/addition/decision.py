# src/artifact/decision/computation/vector/addition/decision.py

"""
Module: artfifact.decision.computation.vector.addition.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import VectorComputationDecision, Permission
from request import VectorAdditionPermissionRequest, VectorAdditionRequest


class VectorAdditionDecision(
    VectorComputationDecision[
        VectorAdditionPermissionRequest, VectorAdditionRequest
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: Optional[VectorAdditionRequest]
        permission_request: Optional[VectorAdditionPermissionRequest]

    Provides:

    Super Class:
        VectorComputationDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[VectorAdditionRequest] | None = None,
            permission_request: Optional[VectorAdditionPermissionRequest] | None = None,

    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[VectorAdditionRequest]
            permission_request: Optional[VectorAdditionPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
    
    @property
    def transaction_request(self) -> Optional[VectorAdditionRequest]:
        return super().transaction_request
    
    @property
    def permission_request(self) -> Optional[VectorAdditionPermissionRequest]:
        return super().permission_request