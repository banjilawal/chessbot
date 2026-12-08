# src/artifact/decision/computation/tree/sequence/decision.py

"""
Module: artfifact.decision.computation.tree.sequence.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional

from artifcat import Permission, TreeDecision
from request import SequenceTreePermissionRequest, SequenceTreeRequest


class SequenceTreeDecision(
    TreeDecision[
        SequenceTreePermissionRequest,
        SequenceTreeRequest
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: Optional[SequenceTreeRequest]
        permission_request: Optional[SequenceTreePermissionRequest]
        
    Provides:

    Super Class:
        TreeDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[SequenceTreeRequest] | None = None,
            permission_request: Optional[SequenceTreePermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[SequenceTreeRequest]
            permission_request: Optional[SequenceTreePermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[SequenceTreeRequest]:
        return super().transaction_request
    
    @property
    def permission_request(self) -> Optional[SequenceTreePermissionRequest]:
        return super().permission_request