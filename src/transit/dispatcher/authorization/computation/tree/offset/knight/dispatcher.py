# src/transit/dispatcher/authorization/computation/tree/offset/knight/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.offset.knight.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import KnightTreeDecision
from authorization import KnightTreePermitter
from request import KnightTreePermissionRequest
from transit import OffsetTreePermissionDispatcher
from util import LoggingLevelRouter


class KnightTreePermissionDispatcher(
    OffsetTreePermissionDispatcher[KnightTreePermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between KnightTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: KnightTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> KnightTreeDecision

    Super Class:
       OffsetTreePermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[KnightTreePermitter] | None = None):
        """
        Args:
             permitter: Optional[KnightTreePermitter]
        """
        super().__init__(permitter=permitter or KnightTreePermitter())
        
    @property
    def permitter(self) -> KnightTreePermitter:
        return cast(KnightTreePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> KnightTreeDecision:
        """
        Make a decision about a TreeKnightTreeRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TreeKnightTreeRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            KnightTreeDecision
        Raises:
            KnightTreePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return KnightTreeDecision.denial(
                exception=KnightTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTreePermissionDispatcherException.MSG,
                    err_code=KnightTreePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for offset processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return KnightTreeDecision.denial(
                exception=KnightTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTreePermissionDispatcherException.MSG,
                    err_code=KnightTreePermissionDispatcherException.ERR_CODE,
                    ex=KnightTreePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KnightTreePermissionRequestNullException.MSG,
                        err_code=KnightTreePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return KnightTreeDecision.denial(
                exception=KnightTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTreePermissionDispatcherException.MSG,
                    err_code=KnightTreePermissionDispatcherException.ERR_CODE,
                    ex=KnightTreeRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KnightTreeRequestNullException.MSG,
                        err_code=KnightTreeRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return KnightTreeDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )