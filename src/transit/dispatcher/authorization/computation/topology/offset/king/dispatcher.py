# src/transit/dispatcher/authorization/computation/topology/offset/king/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.offset.king.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import KingTopologyDecision
from authorization import KingTopologyPermitter
from request import KingTopologyPermissionRequest
from transit import OffsetTopologyPermissionDispatcher
from util import LoggingLevelRouter


class KingTopologyPermissionDispatcher(
    OffsetTopologyPermissionDispatcher[
        KingTopologyPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among KingTopologyPermitter instances.

    Attributes:
        permitter: KingTopologyPermitter

    Provides:
        -   def execute(candidate: Any) -> KingTopologyDecision

    Super Class:
       OffsetTopologyPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[KingTopologyPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[KingTopologyPermitter]
        """
        super().__init__(permitter=permitter or KingTopologyPermitter())
    
    @property
    def permitter(self) -> KingTopologyPermitter:
        return cast(KingTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> KingTopologyDecision:
        """
        Issue a decision about a KingTopologyRequest.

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
            KingTopologyDecision
        Raises:
            KingTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return KingTopologyDecision.denial(
                exception=KingTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyPermissionDispatcherException.MSG,
                    err_code=KingTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return KingTopologyDecision.denial(
                exception=KingTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyPermissionDispatcherException.MSG,
                    err_code=KingTopologyPermissionDispatcherException.ERR_CODE,
                    ex=KingTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KingTopologyPermissionRequestNullException.MSG,
                        err_code=KingTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return KingTopologyDecision.denial(
                exception=KingTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyPermissionDispatcherException.MSG,
                    err_code=KingTopologyPermissionDispatcherException.ERR_CODE,
                    ex=KingTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KingTopologyRequestNullException.MSG,
                        err_code=KingTopologyRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return KingTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )