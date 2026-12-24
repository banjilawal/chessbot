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
from request import NortheastTopologyPermissionRequest, NortheastTopologyRequest


class NortheastTopologyDecision(
    DiagonalTopologyDecision[
        NortheastTopologyPermissionRequest,
        NortheastTopologyRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: NortheastTopologyRequest
        permission_request: NortheastTopologyPermissionRequest
        
    Provides:

    Super Class:
        DiagonalTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[NortheastTopologyRequest] | None = None,
            permission_request: Optional[NortheastTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[NortheastTopologyRequest]
            permission_request: Optional[NortheastTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[NortheastTopologyRequest]:
        return cast(NortheastTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[NortheastTopologyPermissionRequest]:
        return cast(NortheastTopologyPermissionRequest, super().transaction_request)