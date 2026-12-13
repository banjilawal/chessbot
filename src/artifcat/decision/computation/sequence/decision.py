# src/artifact/decision/computation/sequence/decision.py

"""
Module: artfifact.decision.computation.sequence.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional

from artifcat import ComputationDecision, Permission
from request import SequencePermissionRequest, SequenceRequestCapsule


class SequenceDecision(
    ComputationDecision[
        SequencePermissionRequest, SequenceRequestCapsule
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:

    Provides:

    Super Class:
        ComputationDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[SequenceRequestCapsule] | None = None,
            permission_request: Optional[SequencePermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            permission_request: Optional[P]
            transaction_request: Optional[T]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[SequenceRequestCapsule]:
        return super().transaction_request
    
    @property
    def permission_request(self) -> Optional[SequencePermissionRequest]:
        return super().permission_request