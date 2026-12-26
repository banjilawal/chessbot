# src/transit/dispatcher/authorization/computation/topology/traversal/bishop/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.traversal.bishop.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import BishopTopologyDecision
from authorization import BishopTopologyPermitter
from request import BishopTopologyPermissionRequest
from transit import TraversalTopologyPermissionDispatcher
from util import LoggingLevelRouter


class BishopTopologyPermissionDispatcher(
    TraversalTopologyPermissionDispatcher[
        BishopTopologyPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among BishopTopologyPermitter instances.

    Attributes:
        permitter: BishopTopologyPermitter

    Provides:
        -   def execute(candidate: Any) -> BishopTopologyDecision

    Super Class:
       TraversalTopologyPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[BishopTopologyPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[BishopTopologyPermitter]
        """
        super().__init__(permitter=permitter or BishopTopologyPermitter())
    
    @property
    def permitter(self) -> BishopTopologyPermitter:
        return cast(BishopTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BishopTopologyDecision:
        """
        Issue a decision about a BishopTopologyRequest.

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
            BishopTopologyDecision
        Raises:
            BishopTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyPermissionDispatcherException.MSG,
                    err_code=BishopTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyPermissionDispatcherException.MSG,
                    err_code=BishopTopologyPermissionDispatcherException.ERR_CODE,
                    ex=BishopTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BishopTopologyPermissionRequestNullException.MSG,
                        err_code=BishopTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyPermissionDispatcherException.MSG,
                    err_code=BishopTopologyPermissionDispatcherException.ERR_CODE,
                    ex=BishopTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BishopTopologyRequestNullException.MSG,
                        err_code=BishopTopologyRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return BishopTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )