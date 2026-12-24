# src/transit/dispatcher/authorization/computation/tree/traversal/bishop/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.traversal.bishop.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import BishopTreeDecision
from authorization import BishopTreePermitter
from request import BishopTreePermissionRequest
from transit import TraversalTreePermissionDispatcher
from util import LoggingLevelRouter


class BishopTreePermissionDispatcher(
    TraversalTreePermissionDispatcher[
        BishopTreePermissionRequest
    ]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between BishopTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: BishopTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> BishopTreeDecision

    Super Class:
       TraversalTreePermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[BishopTreePermitter] | None = None):
        """
        Args:
             permitter: Optional[BishopTreePermitter]
        """
        super().__init__(permitter=permitter or BishopTreePermitter())
        
    @property
    def permitter(self) -> BishopTreePermitter:
        return cast(BishopTreePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BishopTreeDecision:
        """
        Make a decision about a TreeBishopTreeRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TreeBishopTreeRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            BishopTreeDecision
        Raises:
            BishopTreePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return BishopTreeDecision.denial(
                exception=BishopTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTreePermissionDispatcherException.MSG,
                    err_code=BishopTreePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for traversal processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return BishopTreeDecision.denial(
                exception=BishopTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTreePermissionDispatcherException.MSG,
                    err_code=BishopTreePermissionDispatcherException.ERR_CODE,
                    ex=BishopTreePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BishopTreePermissionRequestNullException.MSG,
                        err_code=BishopTreePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return BishopTreeDecision.denial(
                exception=BishopTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTreePermissionDispatcherException.MSG,
                    err_code=BishopTreePermissionDispatcherException.ERR_CODE,
                    ex=BishopTreeRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BishopTreeRequestNullException.MSG,
                        err_code=BishopTreeRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return BishopTreeDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )