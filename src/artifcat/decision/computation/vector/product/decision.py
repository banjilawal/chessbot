# src/artifact/decision/computation/vector/product/decision.py

"""
Module: artfifact.decision.computation.vector.product.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import Permission, VectorComputationDecision
from request import ScalarProductPermissionRequest, ScalarProductRequest


class ScalarProductDecision(
    VectorComputationDecision[
        ScalarProductPermissionRequest, ScalarProductRequest
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Product transaction is permitted.

    Attributes:

    Provides:

    Super Class:
        VectorComputationDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[ScalarProductRequest] | None = None,
            permission_request: Optional[ScalarProductPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[ScalarProductRequest]
            permission_request: Optional[ScalarProductPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[ScalarProductRequest]:
        return  super().transaction_request
    
    @property
    def permission_request(self) -> Optional[ScalarProductPermissionRequest]:
        return super().permission_request