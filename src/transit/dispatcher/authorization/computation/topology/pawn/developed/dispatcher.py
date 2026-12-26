# src/transit/dispatcher/authorization/computation/topology/pawn/developed/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.pawn.developed.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import DevelopedTopologyDecision
from authorization import DevelopedTopologyPermitter
from request import DevelopedTopologyPermissionRequest
from transit import PawnTopologyPermissionDispatcher
from util import LoggingLevelRouter


class DevelopedTopologyPermissionDispatcher(
    PawnTopologyPermissionDispatcher[
        DevelopedTopologyPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among DevelopedTopologyPermitter instances.

    Attributes:
        permitter: DevelopedTopologyPermitter

    Provides:
        -   def execute(candidate: Any) -> DevelopedTopologyDecision

    Super Class:
       PawnTopologyPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[DevelopedTopologyPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[DevelopedTopologyPermitter]
        """
        super().__init__(permitter=permitter or DevelopedTopologyPermitter())
    
    @property
    def permitter(self) -> DevelopedTopologyPermitter:
        return cast(DevelopedTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DevelopedTopologyDecision:
        """
        Issue a decision about a DevelopedTopologyRequest.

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
            DevelopedTopologyDecision
        Raises:
            DevelopedTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return DevelopedTopologyDecision.denial(
                exception=DevelopedTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedTopologyPermissionDispatcherException.MSG,
                    err_code=DevelopedTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return DevelopedTopologyDecision.denial(
                exception=DevelopedTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedTopologyPermissionDispatcherException.MSG,
                    err_code=DevelopedTopologyPermissionDispatcherException.ERR_CODE,
                    ex=DevelopedTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=DevelopedTopologyPermissionRequestNullException.MSG,
                        err_code=DevelopedTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return DevelopedTopologyDecision.denial(
                exception=DevelopedTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedTopologyPermissionDispatcherException.MSG,
                    err_code=DevelopedTopologyPermissionDispatcherException.ERR_CODE,
                    ex=DevelopedTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=DevelopedTopologyRequestNullException.MSG,
                        err_code=DevelopedTopologyRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return DevelopedTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )