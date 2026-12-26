# src/authorization/computation/topology/pawn/developed/permitter.py

"""
Module: authorization.computation.topology.pawn.developed.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import DevelopedTopologyDecision
from authorization import PawnTopologyPermitter
from bootstrap import DevelopedTopologyAuthorizationLoader
from request import DevelopedTopologyPermissionRequest, DevelopedTopologyRequest
from util import LoggingLevelRouter


class DevelopedTopologyPermitter(
    PawnTopologyPermitter[
        DevelopedTopologyPermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Perform state and consistency checks on a computation applicant for
            VectorNodeTree corresponding to a developed Pawn offset.

    Attributes:
         loader: DevelopedTopologyAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> DevelopedTopologyDecision

    Super Class:
        OffsetTopologyPermitter
    """
    
    def __init__(
        self,
        loader: Optional[DevelopedTopologyAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[DevelopedTopologyAuthorizationLoader]
        """
        super().__init__(loader=loader or DevelopedTopologyAuthorizationLoader())
    
    @property
    def loader(self) -> DevelopedTopologyAuthorizationLoader:
        return cast(DevelopedTopologyAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DevelopedTopologyDecision:
        """
        Checks if a DevelopedTopologyPermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a DevelopedTopology approval.
        Args:
            candidate: Any
        Returns:
           DevelopedTopologyDecision
        Raises:
            DevelopedTopologyPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case where loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return DevelopedTopologyDecision.denial(
                exception=DevelopedTopologyPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedTopologyPermitterException.MSG,
                    err_code=DevelopedTopologyPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            DevelopedTopologyPermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(DevelopedTopologyRequest,
            bootstrap.transaction_request,
        )

        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return DevelopedTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        