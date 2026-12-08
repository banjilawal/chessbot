# src/artifact/decision/computation/tree/offset/decision.py

"""
Module: artfifact.decision.computation.tree.offset.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional

from artifcat import Permission, TreeDecision
from request import OffsetTreePermissionRequest, OffsetTreeRequest


class OffsetTreeDecision(
    TreeDecision[
        OffsetTreePermissionRequest,
        OffsetTreeRequest
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: Optional[OffsetTreeRequest]
        permission_request: Optional[OffsetTreePermissionRequest]
        
    Provides:

    Super Class:
        TreeDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[OffsetTreeRequest] | None = None,
            permission_request: Optional[OffsetTreePermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[OffsetTreeRequest]
            permission_request: Optional[OffsetTreePermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[OffsetTreeRequest]:
        return super().transaction_request
    
    @property
    def permission_request(self) -> Optional[OffsetTreePermissionRequest]:
        return super().permission_request