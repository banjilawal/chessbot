# src/authorization/permitter/computation/projection/quadrant/permitter.py

"""
Module: authorization.permitter.computation.projection.quadrant.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import QuadrantProjectionDecision
from authorization import ProjectionComputationPermitter
from bootstrap import QuadrantProjectionAuthorizationLoader
from request import QuadrantProjectionPermissionRequest, QuadrantProjectionRequest
from util import LoggingLevelRouter


class QuadrantProjectionComputationPermitter(
    ProjectionComputationPermitter[QuadrantProjectionPermissionRequest]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a decision about a ComputationPermissionRequest.

    Attributes:
        loader: QuadrantProjectionAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> QuadrantProjectionDecision

    Super Class:
        ComputationPermitter
    """

    def __init__(self, loader: Optional[QuadrantProjectionAuthorizationLoader] | None = None):
        """
        Args:
            loader: Optional[QuadrantProjectionAuthorizationLoader]
        """
        super().__init__(loader=loader or QuadrantProjectionAuthorizationLoader())
        
    @property
    def loader(self) -> QuadrantProjectionAuthorizationLoader:
        return cast(QuadrantProjectionAuthorizationLoader, super().loader)
        

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> QuadrantProjectionDecision:
        """
        Checks if a QuadrantProjectionPermissionRequest can be granted.

        Action:
            1.  Send an exception chain in the Decision either
                    -   The request cannot be loaded.
                    -   The node is empty.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           QuadrantProjectionDecision
        Raises:
            QuadrantProjectionPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case that loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate=candidate)
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return QuadrantProjectionDecision.denial(
                exception=QuadrantProjectionPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectionPermitterException.MSG,
                    err_code=QuadrantProjectionPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Extract the transaction_request for processing. ---#
        permission_request = cast(QuadrantProjectionPermissionRequest, bootstrap.permission_request)
        transaction_request = cast(QuadrantProjectionRequest, bootstrap.transaction_request)
        
        # Handle the case that that the node is empty.
        if transaction_request.node.is_empty:
            # Send the exception chain in the denial.
            return QuadrantProjectionDecision.denial(
                exception=QuadrantProjectionPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectionPermitterException.MSG,
                    err_code=QuadrantProjectionPermitterException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    ),
                )
            )
        # --- Forward the approval. ---#
        return QuadrantProjectionDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )

        