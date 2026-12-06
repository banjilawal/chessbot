# src/transit/dispatcher/authorization/computation/topology/offset/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.offset.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import OffsetTopologyDecision
from authorization import OffsetTopologyPermitter
from request import OffsetTopologyPermissionRequest, OffsetTopologyRequest
from transit import TopologyPermissionDispatcher
from util import LoggingLevelRouter


class OffsetTopologyPermissionDispatcher(
    TopologyPermissionDispatcher[OffsetTopologyPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between OffsetTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: OffsetTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> OffsetTopologyDecision

    Super Class:
        TopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[OffsetTopologyPermitter] | None = None):
        """
        Args:
             permitter: Optional[OffsetTopologyPermitter]
        """
        super().__init__(permitter=permitter or OffsetTopologyPermitter())
        
    @property
    def permitter(self) -> OffsetTopologyPermitter:
        return cast(OffsetTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> OffsetTopologyDecision:
        """
        Make a decision about a OffsetTopologyRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the OffsetTopologyRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            OffsetTopologyDecision
        Raises:
            OffsetTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # Handle the case that the permitter does not grant permission.
        decision = self.permitter.execute(candidate)
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return OffsetTopologyDecision.denial(
                exception=OffsetTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTopologyPermissionDispatcherException.MSG,
                    err_code=OffsetTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for axial processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            return OffsetTopologyDecision.denial(
                exception=OffsetTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTopologyPermissionDispatcherException.MSG,
                    err_code=OffsetTopologyPermissionDispatcherException.ERR_CODE,
                    ex=OffsetTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OffsetTopologyPermissionRequestNullException.MSG,
                        err_code=OffsetTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            return OffsetTopologyDecision.denial(
                exception=OffsetTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTopologyPermissionDispatcherException.MSG,
                    err_code=OffsetTopologyPermissionDispatcherException.ERR_CODE,
                    ex=OffsetTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OffsetTopologyRequestNullException.MSG,
                        err_code=OffsetTopologyRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return OffsetTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )