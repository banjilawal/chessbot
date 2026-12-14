# src/artifact/decision/computation/sequence/diagonal/decision.py

"""
Module: artfifact.decision.computation.sequence.diagonal.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import DiagonalSequenceDecision, Permission
from request import NorthwestSequencePermissionRequest, NorthwestSequenceRequest


class NorthwestSequenceDecision(
    DiagonalSequenceDecision[
        NorthwestSequencePermissionRequest,
        NorthwestSequenceRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: NorthwestSequenceRequest
        permission_request: NorthwestSequencePermissionRequest
        
    Provides:

    Super Class:
        DiagonalSequenceDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[NorthwestSequenceRequest] | None = None,
            permission_request: Optional[NorthwestSequencePermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[NorthwestSequenceRequest]
            permission_request: Optional[NorthwestSequencePermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[NorthwestSequenceRequest]:
        return cast(NorthwestSequenceRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[NorthwestSequencePermissionRequest]:
        return cast(NorthwestSequencePermissionRequest, super().transaction_request)