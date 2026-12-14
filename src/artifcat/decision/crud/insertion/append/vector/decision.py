# src/artifact/decision/crud/insertion/append/vector/decision.py

"""
Module: artfifact.decision.crud.insertion.append.vector.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import AppendNodeDecision, Permission
from request import AppendVectorNodePermissionRequest, AppendVectorNodeRequest


class AppendVectorNodeDecision(
    AppendNodeDecision[
        AppendVectorNodePermissionRequest, 
        AppendVectorNodeRequest
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if an AppendVectorNode transaction is permitted.

    Attributes:
        transaction_request: Optional[AppendVectorNodeRequest]
        permission_request: Optional[AppendVectorNodePermissionRequest]

    Provides:

    Super Class:
        AppendNodeDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[AppendVectorNodeRequest] | None = None,
            permission_request: Optional[AppendVectorNodePermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[AppendVectorNodeRequest]
            permission_request: Optional[AppendVectorNodePermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[AppendVectorNodeRequest]:
        return super().transaction_request
    
    @property
    def permission_request(self) -> Optional[AppendVectorNodePermissionRequest]:
        return super().permission_request
        
    