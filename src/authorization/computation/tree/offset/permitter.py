# src/authorization/computation/tree/offset.py

"""
Module: authorization.computation.tree.offset
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import BatchOffsetDecision
from authorization import TreePermitter
from bootstrap import BatchOffsetAuthorizationLoader
from err import EmptyVectorNodeException, OffsetTreePermitterException
from request import BatchOffsetPermissionRequest, BatchOffsetRequest
from util import LoggingLevelRouter


class OffsetTreePermitter(TreePermitter):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a treeDecision about a TreePermissionRequest then forward
            that treeDecision to a TreeWorker.

    Attributes:
         loader: OffsetTreeAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> OffsetTreeDecision

    Super Class:
        TreePermitter
    """
    
    def __init__(
        self,
        loader: Optional[BatchOffsetAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[OffsetTreeAuthorizationLoader]
        """
        super().__init__(loader=loader or BatchOffsetAuthorizationLoader())
    
    @property
    def loader(self) -> BatchOffsetAuthorizationLoader:
        return cast(BatchOffsetAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BatchOffsetDecision:
        """
        Checks if a OffsetTreePermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a OffsetTree approval.
        Args:
            candidate: Any
        Returns:
           OffsetTreeDecision
        Raises:
            OffsetTreePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=OffsetTreePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreePermitterException.MSG,
                    err_code=OffsetTreePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_PERMISSION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            BatchOffsetPermissionRequest,
            bootstrap.permission_request,
        )
        transaction_request = cast(BatchOffsetRequest,
            bootstrap.transaction_request,
        )
        
        # Handle the case that the root is empty
        if transaction_request.origin.is_empty:
            # Send the exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=OffsetTreePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreePermitterException.MSG,
                    err_code=OffsetTreePermitterException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    ),
                )
            )

        # --- Forward the approval. ---#
        return BatchOffsetDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        