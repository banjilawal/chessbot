# src/transit/dispatcher/authorization/computation/topology/traversal/rook/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.traversal.rook.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import RookTopologyDecision
from authorization import RookTopologyPermitter
from request import RookTopologyPermissionRequest
from transit import TraversalTopologyPermissionDispatcher
from util import LoggingLevelRouter


class RookpTopologyPermissionDispatcher(
    TraversalTopologyPermissionDispatcher[RookTopologyPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between RookTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: RookTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> RookTopologyDecision

    Super Class:
       TraversalTopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[RookTopologyPermitter] | None = None):
        """
        Args:
             permitter: Optional[RookTopologyPermitter]
        """
        super().__init__(permitter=permitter or RookTopologyPermitter())
        
    @property
    def permitter(self) -> RookTopologyPermitter:
        return cast(RookTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> RookTopologyDecision:
        """
        Make a decision about a TopologyRookTopologyRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TopologyRookTopologyRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            RookTopologyDecision
        Raises:
            RookTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return RookTopologyDecision.denial(
                exception=RookTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTopologyPermissionDispatcherException.MSG,
                    err_code=RookTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for traversal processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return RookTopologyDecision.denial(
                exception=RookTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTopologyPermissionDispatcherException.MSG,
                    err_code=RookTopologyPermissionDispatcherException.ERR_CODE,
                    ex=RookTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=RookTopologyPermissionRequestNullException.MSG,
                        err_code=RookTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return RookTopologyDecision.denial(
                exception=RookTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTopologyPermissionDispatcherException.MSG,
                    err_code=RookTopologyPermissionDispatcherException.ERR_CODE,
                    ex=RookTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=RookTopologyRequestNullException.MSG,
                        err_code=RookTopologyRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return RookTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )