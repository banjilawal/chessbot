# src/transit/dispatcher/authorization/computation/topology/traversal/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.traversal.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import TraversalTopologyDecision
from authorization import TraversalTopologyPermitter
from request import TraversalTopologyPermissionRequest
from transit import TopologyPermissionDispatcher
from util import LoggingLevelRouter


class TraversalTopologyPermissionDispatcher(
    TopologyPermissionDispatcher[TraversalTopologyPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between TraversalTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: TraversalTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> TraversalTopologyDecision

    Super Class:
       TopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[TraversalTopologyPermitter] | None = None):
        """
        Args:
             permitter: Optional[TraversalTopologyPermitter]
        """
        super().__init__(permitter=permitter or TraversalTopologyPermitter())
        
    @property
    def permitter(self) -> TraversalTopologyPermitter:
        return cast(TraversalTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TraversalTopologyDecision:
        """
        Make a decision about a TopologyTraversalTopologyRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TopologyTraversalTopologyRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            TraversalTopologyDecision
        Raises:
            TraversalTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return TraversalTopologyDecision.denial(
                exception=TraversalTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TraversalTopologyPermissionDispatcherException.MSG,
                    err_code=TraversalTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for traversal processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            return TraversalTopologyDecision.denial(
                exception=TraversalTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TraversalTopologyPermissionDispatcherException.MSG,
                    err_code=TraversalTopologyPermissionDispatcherException.ERR_CODE,
                    ex=TraversalTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TraversalTopologyPermissionRequestNullException.MSG,
                        err_code=TraversalTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            return TraversalTopologyDecision.denial(
                exception=TraversalTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TraversalTopologyPermissionDispatcherException.MSG,
                    err_code=TraversalTopologyPermissionDispatcherException.ERR_CODE,
                    ex=TraversalTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TraversalTopologyRequestNullException.MSG,
                        err_code=TraversalTopologyRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return TraversalTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )