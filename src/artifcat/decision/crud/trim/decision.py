# src/artifact/decision/crud/trim/decision.py

"""
Module: artfifact.decision.crud.trim.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, TypeVar

from artifcat import CrudDecision, Permission
from request import ChainTrimPermissionRequest, ChainTrimRequest

P = TypeVar("P", bound="ChainTrimPermissionRequest")
T = TypeVar("T", bound="ChainTrimRequest")


class ChainTrimDecision(CrudDecision[P, T], ABC, Generic[P, T]):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Crud transaction is permitted.

    Attributes:
        permission_request: Optional[P]
        transaction_request: Optional[T]

    Provides:

    Super Class:
        CrudDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            transaction_request: Optional[T] | None = None,
            permission_request: Optional[P] | None = None,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: optional[Exception]
            permission_request: optional[P]
            transaction_request: Optional[T]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
