# src/transit/dispatcher/authorization/computation/topology/traversal/queen/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.traversal.queen.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import QueenTopologyDecision
from authorization import QueenTopologyPermitter
from request import QueenTopologyPermissionRequest
from transit import TraversalTopologyPermissionDispatcher
from util import LoggingLevelRouter


class QueenTopologyPermissionDispatcher(
    TraversalTopologyPermissionDispatcher[QueenTopologyPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between QueenTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: QueenTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> QueenTopologyDecision

    Super Class:
       TraversalTopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[QueenTopologyPermitter] | None = None):
        """
        Args:
             permitter: Optional[QueenTopologyPermitter]
        """
        super().__init__(permitter=permitter or QueenTopologyPermitter())
        
    @property
    def permitter(self) -> QueenTopologyPermitter:
        return cast(QueenTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> QueenTopologyDecision:
        """
        Make a decision about a TopologyQueenTopologyRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TopologyQueenTopologyRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            QueenTopologyDecision
        Raises:
            QueenTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return QueenTopologyDecision.denial(
                exception=QueenTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyPermissionDispatcherException.MSG,
                    err_code=QueenTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for traversal processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return QueenTopologyDecision.denial(
                exception=QueenTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyPermissionDispatcherException.MSG,
                    err_code=QueenTopologyPermissionDispatcherException.ERR_CODE,
                    ex=QueenTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QueenTopologyPermissionRequestNullException.MSG,
                        err_code=QueenTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return QueenTopologyDecision.denial(
                exception=QueenTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyPermissionDispatcherException.MSG,
                    err_code=QueenTopologyPermissionDispatcherException.ERR_CODE,
                    ex=QueenTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QueenTopologyRequestNullException.MSG,
                        err_code=QueenTopologyRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return QueenTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )