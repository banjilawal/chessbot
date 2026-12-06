# src/transit/dispatcher/computation/topology/traversal/bishop/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.traversal.bishop.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import BishopTopology
from request import BishopTopologyRequest
from transit import TraversalTopologyDispatcher
from util import LoggingLevelRouter



class BishopTopologyDispatcher(
    TraversalTopologyDispatcher[BishopTopologyRequest]
):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: BishopTopology
        
    Provides:
        -   def  execute(self, request: BishopTopologyRequest) -> ComputationResult

    Super Class:
        TopologyDispatcher
    """
    
    def __init__(self, worker: Optional[BishopTopology] | None = None):
        """
        Args:
            worker: Optional[BishopTopology]
        """
        super().__init__(worker=worker or BishopTopology())
        
    @property
    def worker(self) -> BishopTopology:
        return cast(BishopTopology, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: BishopTopologyRequest) -> ComputationResult:
        """
        Send BishopTopologyComputationRequest to a worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  If the computation result is empy send a ComputationResult.empty otherwise, send
                the success result.
        Args:
            request: BishopTopologyComputationRequest
        Result:
            ComputationResult[List[BishopTopology]]
        Raises:
            BishopTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                BishopTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyDispatcherException.MSG,
                    err_code=BishopTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(value)
