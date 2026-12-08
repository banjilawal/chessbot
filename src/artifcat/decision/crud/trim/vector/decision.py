# src/artifact/decision/crud/trim/vector/decision.py

"""
Module: artfifact.decision.crud.trim.vector.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional

from artifcat import ChainTrimDecision, Permission
from request import VectorChainTrimPermissionRequest, VectorChainTrimRequest


class VectorChainTrimDecision(
    ChainTrimDecision[
        VectorChainTrimPermissionRequest,
        VectorChainTrimRequest
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Crud transaction is permitted.

    Attributes:
        transaction_request: Optional[VectorChainTrimRequest]
        permission_request: Optional[VectorChainTrimPermissionRequest]

    Provides:

    Super Class:
        ChainTrimDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[VectorChainTrimRequest] | None = None,
            permission_request: Optional[VectorChainTrimPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[VectorChainTrimRequest]
            permission_request: Optional[VectorChainTrimPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
        
    @property
    def transaction_request(self) -> Optional[VectorChainTrimRequest]:
        return self._transaction_request
    
    @property
    def permission_request(self) -> Optional[VectorChainTrimPermissionRequest]:
        return self._permission_request