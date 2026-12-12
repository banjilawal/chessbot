# src/artifact/decision/crud/search/chain/vector/decision.py

"""
Module: artfifact.decision.crud.search.chain.vector.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional

from artifcat import SearchDecision, Permission
from request import VectorSearchPermissionRequest, VectorSearchRequest


class VectorSearchDecision(
    SearchDecision[
        VectorSearchPermissionRequest,
        VectorSearchRequest
    ]
):
    
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if an VectorSearch transaction is permitted.

    Attributes:
        transaction_request: Optional[VectorSearchRequest]
        permission_request: Optional[VectorSearchPermissionRequest]

    Provides:

    Super Class:
        SearchDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[VectorSearchRequest] | None = None,
            permission_request: Optional[VectorSearchPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[VectorSearchRequest]
            permission_request: Optional[VectorSearchPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[VectorSearchRequest]:
        return super().transaction_request
    
    @property
    def permission_request(self) -> Optional[VectorSearchPermissionRequest]:
        return super().permission_request


    
