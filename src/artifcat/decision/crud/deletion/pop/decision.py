# src/artifact/decision/crud/deletion/pop/decision.py

"""
Module: artfifact.decision.crud.deletion.pop.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar

from artifcat import DeletionDecision, Permission
from request import PopRequest

P = TypeVar("P", bound="PopPermissionRequest")
T = TypeVar("T", bound="PopRequest")


class PopDecision(DeletionDecision[P, T], Generic[P, T]):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Crud transaction is permitted.

    Attributes:
        permission: Permission
        exception: optional[Exception]
        permission_request: optional[P]
        transaction_request: Optional[T]

    Provides:

    Super Class:
        DeletionDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[T] | None = None,
            permission_request: Optional[P] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: optional[Exception]
            permission_request: optional[P]
            transaction_request: Optional[T]
        """
        super().__init__(
            permission=permission,
            exception=exception,
            transaction_request=transaction_request,
            permission_request=permission_request,
        )