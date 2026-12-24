# src/transit/dispatcher/authorization/computation/topology/traversal/bishop/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.traversal.bishop.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import BishopTopologyDecision
from authorization import BishopTopologyPermitter
from request import BishopTopologyPermissionRequest
from transit import TraversalTopologyPermissionDispatcher
from util import LoggingLevelRouter


class BishopTopologyPermissionDispatcher(
    TraversalTopologyPermissionDispatcher[
        BishopTopologyPermissionRequest
    ]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between BishopTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: BishopTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> BishopTopologyDecision

    Super Class:
       TraversalTopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[BishopTopologyPermitter] | None = None):
        """
        Args:
             permitter: Optional[BishopTopologyPermitter]
        """
        super().__init__(permitter=permitter or BishopTopologyPermitter())
        
    @property
    def permitter(self) -> BishopTopologyPermitter:
        return cast(BishopTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BishopTopologyDecision:
        """
        Make a decision about a TopologyBishopTopologyRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TopologyBishopTopologyRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            BishopTopologyDecision
        Raises:
            BishopTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyPermissionDispatcherException.MSG,
                    err_code=BishopTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for traversal processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyPermissionDispatcherException.MSG,
                    err_code=BishopTopologyPermissionDispatcherException.ERR_CODE,
                    ex=BishopTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BishopTopologyPermissionRequestNullException.MSG,
                        err_code=BishopTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyPermissionDispatcherException.MSG,
                    err_code=BishopTopologyPermissionDispatcherException.ERR_CODE,
                    ex=BishopTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BishopTopologyRequestNullException.MSG,
                        err_code=BishopTopologyRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return BishopTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )