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
    TraversalTopologyPermissionDispatcher[
        QueenTopologyPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among QueenTopologyPermitter instances.

    Attributes:
        permitter: QueenTopologyPermitter

    Provides:
        -   def execute(candidate: Any) -> QueenTopologyDecision

    Super Class:
       TraversalTopologyPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[QueenTopologyPermitter] | None = None,
    ):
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
        Issue a decision about a QueenTopologyRequest.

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
            QueenTopologyDecision
        Raises:
            QueenTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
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
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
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
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return QueenTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )