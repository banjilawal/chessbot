# src/authorization/permitter/computation/topology/traversal/rook/permitter.py

"""
Module: authorization.permitter.computation.topology.traversal.rook.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import RookTopologyDecision
from authorization import TraversalTopologyPermitter
from bootstrap import RookTopologyAuthorizationLoader
from request import RookTopologyPermissionRequest, RookTopologyRequest

from util import LoggingLevelRouter


class RookTopologyPermitter(
    TraversalTopologyPermitter[
        RookTopologyPermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a topologyDecision about a TopologyPermissionRequest then forward
            that topologyDecision to a TopologyWorker.

    Attributes:
         loader: RookTopologyAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> RookTopologyDecision

    Super Class:
        TraversalTopologyPermitter
    """
    
    def __init__(
        self,
        loader: Optional[RookTopologyAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[RookTopologyAuthorizationLoader]
        """
        super().__init__(loader=loader or RookTopologyAuthorizationLoader())
    
    @property
    def loader(self) -> RookTopologyAuthorizationLoader:
        return cast(RookTopologyAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> RookTopologyDecision:
        """
        Checks if a RookTopologyPermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a RookTopology approval.
        Args:
            candidate: Any
        Returns:
           RookTopologyDecision
        Raises:
            RookTopologyPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return RookTopologyDecision.denial(
                exception=RookTopologyPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTopologyPermitterException.MSG,
                    err_code=RookTopologyPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            RookTopologyPermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(RookTopologyRequest,
            bootstrap.transaction_request,
        )

        # --- Forward the approval. ---#
        return RookTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        