# src/transit/dispatcher/authorization/computation/topology/pawn/opening/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.pawn.opening.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import OpeningTopologyDecision
from authorization import OpeningTopologyPermitter
from request import OpeningTopologyPermissionRequest
from transit import PawnTopologyPermissionDispatcher
from util import LoggingLevelRouter


class OpeningTopologyPermissionDispatcher(
    PawnTopologyPermissionDispatcher[
        OpeningTopologyPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among OpeningTopologyPermitter instances.

    Attributes:
        permitter: OpeningTopologyPermitter

    Provides:
        -   def execute(candidate: Any) -> OpeningTopologyDecision

    Super Class:
       PawnTopologyPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[OpeningTopologyPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[OpeningTopologyPermitter]
        """
        super().__init__(permitter=permitter or OpeningTopologyPermitter())
    
    @property
    def permitter(self) -> OpeningTopologyPermitter:
        return cast(OpeningTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> OpeningTopologyDecision:
        """
        Issue a decision about a OpeningTopologyRequest.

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
            OpeningTopologyDecision
        Raises:
            OpeningTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return OpeningTopologyDecision.denial(
                exception=OpeningTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningTopologyPermissionDispatcherException.MSG,
                    err_code=OpeningTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return OpeningTopologyDecision.denial(
                exception=OpeningTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningTopologyPermissionDispatcherException.MSG,
                    err_code=OpeningTopologyPermissionDispatcherException.ERR_CODE,
                    ex=OpeningTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OpeningTopologyPermissionRequestNullException.MSG,
                        err_code=OpeningTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return OpeningTopologyDecision.denial(
                exception=OpeningTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningTopologyPermissionDispatcherException.MSG,
                    err_code=OpeningTopologyPermissionDispatcherException.ERR_CODE,
                    ex=OpeningTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OpeningTopologyRequestNullException.MSG,
                        err_code=OpeningTopologyRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return OpeningTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )