# src/transit/dispatcher/authorization/computation/projection/axis/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.projection.axis.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import AxisProjectionDecision
from authorization import AxisProjectionPermitter
from request import AxisProjectionPermissionRequest, AxisProjectionRequest
from transit import ProjectionPermissionDispatcher
from util import LoggingLevelRouter


class AxisProjectionPermissionDispatcher(
    ProjectionPermissionDispatcher[AxisProjectionPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between AxisProjectionPermitters then send the results
            back to clients.

    Attributes:
        permitter: AxisProjectionPermitter

    Provides:
        -   def  execute(candidate: Any) -> AxisProjectionDecision

    Super Class:
        ProjectionPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[AxisProjectionPermitter] | None = None):
        """
        Args:
             permitter: Optional[AxisProjectionPermitter]
        """
        super().__init__(permitter=permitter or AxisProjectionPermitter())
        
    @property
    def permitter(self) -> AxisProjectionPermitter:
        return cast(AxisProjectionPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AxisProjectionDecision:
        """
        Make a decision about a AxisProjectionRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the AxisProjectionRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            AxisProjectionDecision
        Raises:
            AxisProjectionPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # Handle the case that the permitter does not grant permission.
        decision = self.permitter.execute(candidate)
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return AxisProjectionDecision.denial(
                exception=AxisProjectionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionPermissionDispatcherException.MSG,
                    err_code=AxisProjectionPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for axial processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            return AxisProjectionDecision.denial(
                exception=AxisProjectionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionPermissionDispatcherException.MSG,
                    err_code=AxisProjectionPermissionDispatcherException.ERR_CODE,
                    ex=AxisProjectionPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AxisProjectionPermissionRequestNullException.MSG,
                        err_code=AxisProjectionPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            return AxisProjectionDecision.denial(
                exception=AxisProjectionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionPermissionDispatcherException.MSG,
                    err_code=AxisProjectionPermissionDispatcherException.ERR_CODE,
                    ex=AxisProjectionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AxisProjectionRequestNullException.MSG,
                        err_code=AxisProjectionRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return AxisProjectionDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )