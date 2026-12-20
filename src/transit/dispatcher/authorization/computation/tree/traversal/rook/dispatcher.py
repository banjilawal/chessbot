# src/transit/dispatcher/authorization/computation/tree/traversal/rook/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.traversal.rook.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import RookTreeDecision
from authorization import RookTreePermitter
from request import RookTreePermissionRequest
from transit import TraversalTreePermissionDispatcher
from util import LoggingLevelRouter


class RookTreePermissionDispatcher(
    TraversalTreePermissionDispatcher[RookTreePermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between RookTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: RookTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> RookTreeDecision

    Super Class:
       TraversalTreePermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[RookTreePermitter] | None = None):
        """
        Args:
             permitter: Optional[RookTreePermitter]
        """
        super().__init__(permitter=permitter or RookTreePermitter())
        
    @property
    def permitter(self) -> RookTreePermitter:
        return cast(RookTreePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> RookTreeDecision:
        """
        Make a decision about a TreeRookTreeRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TreeRookTreeRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            RookTreeDecision
        Raises:
            RookTreePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return RookTreeDecision.denial(
                exception=RookTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTreePermissionDispatcherException.MSG,
                    err_code=RookTreePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for traversal processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return RookTreeDecision.denial(
                exception=RookTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTreePermissionDispatcherException.MSG,
                    err_code=RookTreePermissionDispatcherException.ERR_CODE,
                    ex=RookTreePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=RookTreePermissionRequestNullException.MSG,
                        err_code=RookTreePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return RookTreeDecision.denial(
                exception=RookTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTreePermissionDispatcherException.MSG,
                    err_code=RookTreePermissionDispatcherException.ERR_CODE,
                    ex=RookTreeRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=RookTreeRequestNullException.MSG,
                        err_code=RookTreeRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return RookTreeDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )