# src/authorization/permitter/computation/topology/traversal/queen/permitter.py

"""
Module: authorization.permitter.computation.topology.traversal.queen.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import QueenTopologyDecision
from authorization import TraversalTopologyPermitter
from bootstrap import QueenTopologyAuthorizationLoader
from request import QueenTopologyPermissionRequest, QueenTopologyRequest

from util import LoggingLevelRouter


class QueenTopologyPermitter(
    TraversalTopologyPermitter[
        QueenTopologyPermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a topologyDecision about a TopologyPermissionRequest then forward
            that topologyDecision to a TopologyWorker.

    Attributes:
         loader: QueenTopologyAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> QueenTopologyDecision

    Super Class:
        TraversalTopologyPermitter
    """
    
    def __init__(
        self,
        loader: Optional[QueenTopologyAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[QueenTopologyAuthorizationLoader]
        """
        super().__init__(loader=loader or QueenTopologyAuthorizationLoader())
    
    @property
    def loader(self) -> QueenTopologyAuthorizationLoader:
        return cast(QueenTopologyAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> QueenTopologyDecision:
        """
        Checks if a QueenTopologyPermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a QueenTopology approval.
        Args:
            candidate: Any
        Returns:
           QueenTopologyDecision
        Raises:
            QueenTopologyPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return QueenTopologyDecision.denial(
                exception=QueenTopologyPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyPermitterException.MSG,
                    err_code=QueenTopologyPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            QueenTopologyPermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(QueenTopologyRequest,
            bootstrap.transaction_request,
        )

        # --- Forward the approval. ---#
        return QueenTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        