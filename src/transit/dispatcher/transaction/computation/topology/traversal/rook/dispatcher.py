# src/transit/dispatcher/computation/topology/traversal/rook/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.traversal.rook.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import RookTopology
from request import RookTopologyRequest
from transit import TraversalTopologyDispatcher
from util import LoggingLevelRouter


class RookTopologyDispatcher(
    TraversalTopologyDispatcher[
        RookTopologyRequest
    ]
):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: RookTopology
        
    Provides:
        -   def execute(self, request: RookTopologyRequest) -> ComputationResult

    Super Class:
        TraversalTopologyDispatcher
    """
    
    def __init__(self, worker: Optional[RookTopology] | None = None):
        """
        Args:
            worker: Optional[RookTopology]
        """
        super().__init__(worker=worker or RookTopology())
        
    @property
    def worker(self) -> RookTopology:
        return cast(RookTopology, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: RookTopologyRequest) -> ComputationResult:
        """
        Send RookTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: RookTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            RookTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- HANDOFF_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                RookTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTopologyDispatcherException.MSG,
                    err_code=RookTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(value)
