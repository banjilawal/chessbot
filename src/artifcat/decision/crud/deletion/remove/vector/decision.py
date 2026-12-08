# src/artifact/decision/crud/deletion/remove/vector/decision.py

"""
Module: artfifact.decision.crud.deletion.remove.vector.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import Permission, RemoveNodeDecision
from request import RemoveVectorNodePermissionRequest, RemoveVectorNodeRequest


class RemoveVectorNodeDecision(
    RemoveNodeDecision[
        RemoveVectorNodePermissionRequest,
        RemoveVectorNodeRequest
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Crud transaction is permitted.

    Attributes:
        transaction_request: Optional[RemoveVectorNodeRequest]
        permission_request: Optional[RemoveVectorNodePermissionRequest]

    Provides:

    Super Class:
        RemoveNodeDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            transaction_request: Optional[RemoveVectorNodeRequest] | None = None,
            permission_request: Optional[RemoveVectorNodePermissionRequest] | None = None,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[RemoveVectorNodeRequest]
            permission_request: Optional[RemoveVectorNodePermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[RemoveVectorNodeRequest]:
        return super().transaction_request
    
    @property
    def permission_request(self) -> Optional[RemoveVectorNodePermissionRequest]:
        return super().permission_request