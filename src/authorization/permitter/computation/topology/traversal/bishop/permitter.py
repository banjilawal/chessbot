# src/authorization/permitter/computation/topology/traversal/bishop/permitter.py

"""
Module: authorization.permitter.computation.topology.traversal.bishop.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import BishopTopologyDecision
from authorization import TraversalTopologyPermitter
from bootstrap import BishopTopologyAuthorizationLoader
from request import BishopTopologyPermissionRequest, BishopTopologyRequest

from util import LoggingLevelRouter


class BishopTopologyPermitter(
    TraversalTopologyPermitter[
        BishopTopologyPermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a topologyDecision about a TopologyPermissionRequest then forward
            that topologyDecision to a TopologyWorker.

    Attributes:
         loader: BishopTopologyAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> BishopTopologyDecision

    Super Class:
        TraversalTopologyPermitter
    """
    
    def __init__(
        self,
        loader: Optional[BishopTopologyAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[BishopTopologyAuthorizationLoader]
        """
        super().__init__(loader=loader or BishopTopologyAuthorizationLoader())
    
    @property
    def loader(self) -> BishopTopologyAuthorizationLoader:
        return cast(BishopTopologyAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BishopTopologyDecision:
        """
        Checks if a BishopTopologyPermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a BishopTopology approval.
        Args:
            candidate: Any
        Returns:
           BishopTopologyDecision
        Raises:
            BishopTopologyPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyPermitterException.MSG,
                    err_code=BishopTopologyPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            BishopTopologyPermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(BishopTopologyRequest,
            bootstrap.transaction_request,
        )

        # --- Forward the approval. ---#
        return BishopTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        