# src/artifact/decision/computation/topology/diagonal/decision.py

"""
Module: artfifact.decision.computation.topology.diagonal.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import DiagonalTopologyDecision, Permission
from request import NorthwestTopologyPermissionRequest, NorthwestTopologyRequest


class NorthwestTopologyDecision(
    DiagonalTopologyDecision[
        NorthwestTopologyPermissionRequest,
        NorthwestTopologyRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: NorthwestTopologyRequest
        permission_request: NorthwestTopologyPermissionRequest
        
    Provides:

    Super Class:
        DiagonalTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[NorthwestTopologyRequest] | None = None,
            permission_request: Optional[NorthwestTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[NorthwestTopologyRequest]
            permission_request: Optional[NorthwestTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[NorthwestTopologyRequest]:
        return cast(NorthwestTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[NorthwestTopologyPermissionRequest]:
        return cast(NorthwestTopologyPermissionRequest, super().transaction_request)