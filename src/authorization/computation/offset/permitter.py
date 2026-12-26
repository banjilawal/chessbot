# src/authorization/computation/offset/permitter.py

"""
Module: authorization.computation.offset.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import BatchOffsetDecision
from authorization import ComputationPermitter
from bootstrap import BatchOffsetAuthorizationLoader
from err import BatchOffsetPermitterException
from request import BatchOffsetPermissionRequest, BatchOffsetRequest
from util import LoggingLevelRouter


class BatchOffsetPermitter(
    ComputationPermitter[
        BatchOffsetPermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Perform state and consistency checks on a computation applicant for
            VectorNodeTree with a star topology.

    Attributes:
         loader: BatchOffsetAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> BatchOffsetDecision

    Super Class:
        ComputationPermitter
    """
    
    def __init__(
        self,
        loader: Optional[BatchOffsetAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[BatchOffsetAuthorizationLoader]
        """
        super().__init__(loader=loader or BatchOffsetAuthorizationLoader())
    
    @property
    def loader(self) -> BatchOffsetAuthorizationLoader:
        return cast(BatchOffsetAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BatchOffsetDecision:
        """
        Checks if a BatchOffsetPermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if any of the following occur
                -   The loader cannot bootstrap the process.
                -   The transaction contains an empty basis set.
                -   Any transaction.basis item fails vector_validation.
            2.  Otherwise, send a BatchOffset approval.
        Args:
            candidate: Any
        Returns:
           BatchOffsetDecision
        Raises:
            BatchOffsetPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case where loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=BatchOffsetPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BatchOffsetPermitterException.MSG,
                    err_code=BatchOffsetPermitterException.ERR_CODE,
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
        
        # --- RUN_TRANSACTION.BASIS_STATE_CHECKS ---#
        basis = transaction_request.basis
        
        # Handle the case where applicant.basis is empty.
        if basis.is_empty:
            # Send the exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=BatchOffsetAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BatchOffsetAuthorizationLoaderException.MSG,
                    err_code=BatchOffsetAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorBasisException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorBasisException.MSG,
                        err_code=EmptyVectorBasisException.ERR_CODE,
                    )
                )
            )
        # --- Verify items in the basis. ---#
        for item in basis.items:
            # Handle the case where any item is not a save vector.
            item_validation = self.loader.vector_validator.concrete_extractor.execute(
                candidate=item
            )
            if item_validation.is_failure:
                # Send the exception chain in the denial.
                return BatchOffsetDecision.denial(
                    exception=BatchOffsetAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BatchOffsetAuthorizationLoaderException.MSG,
                        err_code=BatchOffsetAuthorizationLoaderException.ERR_CODE,
                        ex=item_validation.exception
                    )
                )
        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return BatchOffsetDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        