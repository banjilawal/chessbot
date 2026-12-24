# src/transit/dispatcher/authorization/computation/topology/offset/knight/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.offset.knight.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import KnightTopologyDecision
from authorization import KnightTopologyPermitter
from request import KnightTopologyPermissionRequest
from transit import OffsetTopologyPermissionDispatcher
from util import LoggingLevelRouter


class KnightTopologyPermissionDispatcher(
    OffsetTopologyPermissionDispatcher[KnightTopologyPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between KnightTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: KnightTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> KnightTopologyDecision

    Super Class:
       OffsetTopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[KnightTopologyPermitter] | None = None):
        """
        Args:
             permitter: Optional[KnightTopologyPermitter]
        """
        super().__init__(permitter=permitter or KnightTopologyPermitter())
        
    @property
    def permitter(self) -> KnightTopologyPermitter:
        return cast(KnightTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> KnightTopologyDecision:
        """
        Make a decision about a TopologyKnightTopologyRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TopologyKnightTopologyRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            KnightTopologyDecision
        Raises:
            KnightTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return KnightTopologyDecision.denial(
                exception=KnightTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTopologyPermissionDispatcherException.MSG,
                    err_code=KnightTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for offset processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return KnightTopologyDecision.denial(
                exception=KnightTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTopologyPermissionDispatcherException.MSG,
                    err_code=KnightTopologyPermissionDispatcherException.ERR_CODE,
                    ex=KnightTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KnightTopologyPermissionRequestNullException.MSG,
                        err_code=KnightTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return KnightTopologyDecision.denial(
                exception=KnightTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTopologyPermissionDispatcherException.MSG,
                    err_code=KnightTopologyPermissionDispatcherException.ERR_CODE,
                    ex=KnightTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KnightTopologyRequestNullException.MSG,
                        err_code=KnightTopologyRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return KnightTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )