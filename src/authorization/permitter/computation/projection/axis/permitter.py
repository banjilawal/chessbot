# src/authorization/permitter/computation/projection/axis/permitter.py

"""
Module: authorization.permitter.computation.projection.axis.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import AxisProjectionDecision
from authorization import ProjectionComputationPermitter
from bootstrap import AxisProjectionAuthorizationLoader
from request import AxisProjectionPermissionRequest, AxisProjectionRequest
from util import LoggingLevelRouter


class AxisProjectionComputationPermitter(
    ProjectionComputationPermitter[AxisProjectionPermissionRequest]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a decision about a ComputationPermissionRequest.

    Attributes:
        loader: AxisProjectionAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> AxisProjectionDecision

    Super Class:
        ComputationPermitter
    """

    def __init__(self, loader: Optional[AxisProjectionAuthorizationLoader] | None = None):
        """
        Args:
            loader: Optional[AxisProjectionAuthorizationLoader]
        """
        super().__init__(loader=loader or AxisProjectionAuthorizationLoader())
        
    @property
    def loader(self) -> AxisProjectionAuthorizationLoader:
        return cast(AxisProjectionAuthorizationLoader, super().loader)
        

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AxisProjectionDecision:
        """
        Checks if a AxisProjectionPermissionRequest can be granted.

        Action:
            1.  Send an exception chain in the Decision either
                    -   The request cannot be loaded.
                    -   The node is empty.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           AxisProjectionDecision
        Raises:
            AxisProjectionPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case that loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate=candidate)
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return AxisProjectionDecision.denial(
                exception=AxisProjectionPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionPermitterException.MSG,
                    err_code=AxisProjectionPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Extract the transaction_request for processing. ---#
        permission_request = cast(AxisProjectionPermissionRequest, bootstrap.permission_request)
        transaction_request = cast(AxisProjectionRequest, bootstrap.transaction_request)
        
        # Handle the case that that the node is empty.
        if transaction_request.node.is_empty:
            # Send the exception chain in the denial.
            return AxisProjectionDecision.denial(
                exception=AxisProjectionPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionPermitterException.MSG,
                    err_code=AxisProjectionPermitterException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    ),
                )
            )
        # --- Forward the approval. ---#
        return AxisProjectionDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )

        