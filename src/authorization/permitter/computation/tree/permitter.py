# src/authorization/permitter/computation/tree/permitter.py

"""
Module: authorization.permitter.computation.tree.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import TreeDecision
from authorization import ComputationPermitter
from bootstrap import TreeAuthorizationLoader
from err import EmptyVectorNodeException, TreePermitterException
from request import TreePermissionRequest, TreeRequest
from util import LoggingLevelRouter


class TreePermitter(
    ComputationPermitter[
        TreePermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a treeDecision about a TreePermissionRequest then forward
            that treeDecision to a TreeWorker.

    Attributes:
        loader: TreeAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> TreeDecision

    Super Class:
        ComputationPermitter
    """
    
    def __init__(self, loader: Optional[TreeAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[TreeAuthorizationLoader]
        """
        super().__init__(loader=loader or TreeAuthorizationLoader())
    
    @property
    def loader(self) -> TreeAuthorizationLoader:
        return cast(TreeAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TreeDecision:
        """
        Checks if a TreePermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a Tree approval.
        Args:
            candidate: Any
        Returns:
           TreeDecision
        Raises:
            TreePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return TreeDecision.denial(
                exception=TreePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreePermitterException.MSG,
                    err_code=TreePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_PERMISSION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(TreePermissionRequest, bootstrap.permission_request)
        transaction_request = cast(TreeRequest, bootstrap.transaction_request)
        
        # Handle the case that the root is empty
        if transaction_request.origin.is_empty:
            # Send the exception chain in the denial.
            return TreeDecision.denial(
                exception=TreePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreePermitterException.MSG,
                    err_code=TreePermitterException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    ),
                )
            )

        # --- Forward the approval. ---#
        return TreeDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        