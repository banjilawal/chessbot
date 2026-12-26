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
    OffsetTopologyPermissionDispatcher[
        KnightTopologyPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among KnightTopologyPermitter instances.

    Attributes:
        permitter: KnightTopologyPermitter

    Provides:
        -   def execute(candidate: Any) -> KnightTopologyDecision

    Super Class:
       OffsetTopologyPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[KnightTopologyPermitter] | None = None,
    ):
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
        Issue a decision about a KnightTopologyRequest.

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
            KnightTopologyDecision
        Raises:
            KnightTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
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
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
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
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return KnightTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )