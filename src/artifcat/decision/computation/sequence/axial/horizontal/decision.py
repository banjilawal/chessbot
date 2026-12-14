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
from request import HorizontalSequencePermissionRequest, HorizontalSequenceRequest


class HorizontalSequenceDecision(
    AxialSequenceDecision[
        HorizontalSequencePermissionRequest,
        HorizontalSequenceRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: HorizontalSequenceRequest
        permission_request: HorizontalSequencePermissionRequest
        
    Provides:

    Super Class:
        AxialSequenceDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[HorizontalSequenceRequest] | None = None,
            permission_request: Optional[HorizontalSequencePermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[HorizontalSequenceRequest]
            permission_request: Optional[HorizontalSequencePermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[HorizontalSequenceRequest]:
        return cast(HorizontalSequenceRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[HorizontalSequencePermissionRequest]:
        return cast(HorizontalSequencePermissionRequest, super().transaction_request)