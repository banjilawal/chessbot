# src/transit/dispatcher/authorization/computation/projection/quadrant/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.projection.quadrant.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import QuadrantProjectionDecision
from authorization import QuadrantProjectionPermitter
from request import QuadrantProjectionPermissionRequest, QuadrantProjectionRequest
from transit import ProjectionPermissionDispatcher
from util import LoggingLevelRouter


class QuadrantProjectionPermissionDispatcher(
    ProjectionPermissionDispatcher[QuadrantProjectionPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between QuadrantProjectionPermitters then send the results
            back to clients.

    Attributes:
        permitter: QuadrantProjectionPermitter

    Provides:
        -   def  execute(candidate: Any) -> QuadrantProjectionDecision

    Super Class:
       ProjectionPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[QuadrantProjectionPermitter] | None = None):
        """
        Args:
             permitter: Optional[QuadrantProjectionPermitter]
        """
        super().__init__(permitter=permitter or QuadrantProjectionPermitter())
        
    @property
    def permitter(self) -> QuadrantProjectionPermitter:
        return cast(QuadrantProjectionPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> QuadrantProjectionDecision:
        """
        Make a decision about a ProjectionQuadrantProjectionRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the ProjectionQuadrantProjectionRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            QuadrantProjectionDecision
        Raises:
            QuadrantProjectionPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return QuadrantProjectionDecision.denial(
                exception=QuadrantProjectionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectionPermissionDispatcherException.MSG,
                    err_code=QuadrantProjectionPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for quadrant processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            return QuadrantProjectionDecision.denial(
                exception=QuadrantProjectionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectionPermissionDispatcherException.MSG,
                    err_code=QuadrantProjectionPermissionDispatcherException.ERR_CODE,
                    ex=QuadrantProjectionPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QuadrantProjectionPermissionRequestNullException.MSG,
                        err_code=QuadrantProjectionPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            return QuadrantProjectionDecision.denial(
                exception=QuadrantProjectionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectionPermissionDispatcherException.MSG,
                    err_code=QuadrantProjectionPermissionDispatcherException.ERR_CODE,
                    ex=QuadrantProjectionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QuadrantProjectionRequestNullException.MSG,
                        err_code=QuadrantProjectionRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return QuadrantProjectionDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )