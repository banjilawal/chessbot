# src/transit/dispatcher/authorization/computation/tree/offset/king/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.offset.king.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import KingTreeDecision
from authorization import KingTreePermitter
from request import KingTreePermissionRequest
from transit import OffsetTreePermissionDispatcher
from util import LoggingLevelRouter


class KingTreePermissionDispatcher(
    OffsetTreePermissionDispatcher[
        KingTreePermissionRequest
    ]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between KingTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: KingTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> KingTreeDecision

    Super Class:
       OffsetTreePermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[KingTreePermitter] | None = None):
        """
        Args:
             permitter: Optional[KingTreePermitter]
        """
        super().__init__(permitter=permitter or KingTreePermitter())
        
    @property
    def permitter(self) -> KingTreePermitter:
        return cast(KingTreePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> KingTreeDecision:
        """
        Make a decision about a TreeKingTreeRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TreeKingTreeRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            KingTreeDecision
        Raises:
            KingTreePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return KingTreeDecision.denial(
                exception=KingTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTreePermissionDispatcherException.MSG,
                    err_code=KingTreePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for offset processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return KingTreeDecision.denial(
                exception=KingTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTreePermissionDispatcherException.MSG,
                    err_code=KingTreePermissionDispatcherException.ERR_CODE,
                    ex=KingTreePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KingTreePermissionRequestNullException.MSG,
                        err_code=KingTreePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return KingTreeDecision.denial(
                exception=KingTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTreePermissionDispatcherException.MSG,
                    err_code=KingTreePermissionDispatcherException.ERR_CODE,
                    ex=KingTreeRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KingTreeRequestNullException.MSG,
                        err_code=KingTreeRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return KingTreeDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )