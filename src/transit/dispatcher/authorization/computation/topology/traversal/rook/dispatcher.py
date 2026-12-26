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


class RookTopologyPermissionDispatcher(
    TraversalTopologyPermissionDispatcher[
        RookTopologyPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among RookTopologyPermitter instances.

    Attributes:
        permitter: RookTopologyPermitter

    Provides:
        -   def execute(candidate: Any) -> RookTopologyDecision

    Super Class:
       TraversalTopologyPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[RookTopologyPermitter] | None = None,
    ):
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
        Issue a decision about a RookTopologyRequest.

        Action:
            1.  Send an exception chain in the denial if either.
                -   The permitter issues a denial.
                -   An approval decision contains either
                    -   A null permission_request.
                    -   A null transaction_request.
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            RookTopologyDecision
        Raises:
            RookTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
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
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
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
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return RookTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )