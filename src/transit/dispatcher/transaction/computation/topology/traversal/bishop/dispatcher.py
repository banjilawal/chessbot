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
    TraversalTopologyDispatcher[
        BishopTopologyRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: BishopTopology
        
    Provides:
        -   def execute(request: BishopTopologyRequest) -> ComputationResult

    Super Class:
        TraversalTopologyDispatcher
    """
    
    def __init__(
        self,
        worker: Optional[BishopTopology] | None = None,
    ):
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
        Send BishopTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: BishopTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            BishopTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- HANDOFF_THE_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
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
        # --- FORWARD_THE_WORK_PRODUCT_TO_THE_CALLER ---#
        solution = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(solution)
