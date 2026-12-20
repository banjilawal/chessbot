# src/transit/dispatcher/authorization/computation/tree/traversal/queen/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.traversal.queen.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import QueenTreeDecision
from authorization import QueenTreePermitter
from request import QueenTreePermissionRequest
from transit import TraversalTreePermissionDispatcher
from util import LoggingLevelRouter


class QueenTreePermissionDispatcher(
    TraversalTreePermissionDispatcher[QueenTreePermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between QueenTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: QueenTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> QueenTreeDecision

    Super Class:
       TraversalTreePermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[QueenTreePermitter] | None = None):
        """
        Args:
             permitter: Optional[QueenTreePermitter]
        """
        super().__init__(permitter=permitter or QueenTreePermitter())
        
    @property
    def permitter(self) -> QueenTreePermitter:
        return cast(QueenTreePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> QueenTreeDecision:
        """
        Make a decision about a TreeQueenTreeRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TreeQueenTreeRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            QueenTreeDecision
        Raises:
            QueenTreePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return QueenTreeDecision.denial(
                exception=QueenTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTreePermissionDispatcherException.MSG,
                    err_code=QueenTreePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for traversal processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return QueenTreeDecision.denial(
                exception=QueenTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTreePermissionDispatcherException.MSG,
                    err_code=QueenTreePermissionDispatcherException.ERR_CODE,
                    ex=QueenTreePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QueenTreePermissionRequestNullException.MSG,
                        err_code=QueenTreePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return QueenTreeDecision.denial(
                exception=QueenTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTreePermissionDispatcherException.MSG,
                    err_code=QueenTreePermissionDispatcherException.ERR_CODE,
                    ex=QueenTreeRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QueenTreeRequestNullException.MSG,
                        err_code=QueenTreeRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return QueenTreeDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )