# src/artifact/decision/computation/sequence/axial/decision.py

"""
Module: artfifact.decision.computation.sequence.axial.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import AxialSequenceDecision, Permission
from request import VerticalSequencePermissionRequest, VerticalSequenceRequest


class VerticalSequenceDecision(
    AxialSequenceDecision[
        VerticalSequencePermissionRequest,
        VerticalSequenceRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: VerticalSequenceRequest
        permission_request: VerticalSequencePermissionRequest
        
    Provides:

    Super Class:
        AxialSequenceDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[VerticalSequenceRequest] | None = None,
            permission_request: Optional[VerticalSequencePermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[VerticalSequenceRequest]
            permission_request: Optional[VerticalSequencePermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[VerticalSequenceRequest]:
        return cast(VerticalSequenceRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[VerticalSequencePermissionRequest]:
        return cast(VerticalSequencePermissionRequest, super().transaction_request)