# src/authorization/permitter/computation/sequence/diagonal/northeast/permitter.py

"""
Module: authorization.permitter.computation.sequence.diagonal.northeast.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import NortheastSequenceDecision
from authorization import DiagonalSequencePermitter
from bootstrap import NortheastSequenceAuthorizationLoader
from request import NortheastSequencePermissionRequest, NortheastSequenceRequest

from util import LoggingLevelRouter


class NortheastSequencePermitter(
    DiagonalSequencePermitter[
        NortheastSequencePermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a sequenceDecision about a SequencePermissionRequest then forward
            that sequenceDecision to a SequenceWorker.

    Attributes:
         loader: NortheastSequenceAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> NortheastSequenceDecision

    Super Class:
        HxialSequencePermitter[
    """
    
    def __init__(
        self,
        loader: Optional[NortheastSequenceAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[NortheastSequenceAuthorizationLoader]
        """
        super().__init__(loader=loader or NortheastSequenceAuthorizationLoader())
    
    @property
    def loader(self) -> NortheastSequenceAuthorizationLoader:
        return cast(NortheastSequenceAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> NortheastSequenceDecision:
        """
        Checks if a NortheastSequencePermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a NortheastSequence approval.
        Args:
            candidate: Any
        Returns:
           NortheastSequenceDecision
        Raises:
            NortheastSequencePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return NortheastSequenceDecision.denial(
                exception=NortheastSequencePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NortheastSequencePermitterException.MSG,
                    err_code=NortheastSequencePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            NortheastSequencePermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(NortheastSequenceRequest,
            bootstrap.transaction_request,
        )

        # --- Forward the approval. ---#
        return NortheastSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        