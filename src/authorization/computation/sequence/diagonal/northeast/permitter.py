# src/authorization/computation/sequence/diagonal/northeast/permitter.py

"""
Module: authorization.computation.sequence.diagonal.northeast.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import NortheastSequenceDecision
from authorization import DiagonalSequencePermitter
from bootstrap import NortheastAuthorizationLoader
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
        1.  Perform state and consistency checks on a northeast diagonal spanning
            VectorNodeChain computation applicant.

    Attributes:
         loader: NortheastAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> NortheastSequenceDecision

    Super Class:
        AxialSequencePermitter[
    """
    
    def __init__(
        self,
        loader: Optional[NortheastAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[NortheastAuthorizationLoader]
        """
        super().__init__(loader=loader or NortheastAuthorizationLoader())
    
    @property
    def loader(self) -> NortheastAuthorizationLoader:
        return cast(NortheastAuthorizationLoader, super().loader)
    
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
        
        # Handle the case where loader does not bootstrap the process.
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
        # --- EXTRACT_THE_PERMISSION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            NortheastSequencePermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(NortheastSequenceRequest,
            bootstrap.transaction_request,
        )

        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return NortheastSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        