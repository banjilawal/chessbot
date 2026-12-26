# src/transit/dispatcher/computation/topology/pawn/opening/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.pawn.opening.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import OpeningTopology
from request import OpeningTopologyRequest
from transit import PawnTopologyDispatcher
from util import LoggingLevelRouter


class OpeningTopologyDispatcher(
    PawnTopologyDispatcher[
        OpeningTopologyRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: OpeningTopology

    Provides:
        -   def execute(request: OpeningTopologyRequest) -> ComputationResult

    Super Class:
        OffsetTopologyDispatcher
    """
    
    def __init__(
        self,
        worker: Optional[OpeningTopology] | None = None,
    ):
        """
        Args:
            worker: Optional[OpeningTopology]
        """
        super().__init__(worker=worker or OpeningTopology())
    
    @property
    def worker(self) -> OpeningTopology:
        return cast(OpeningTopology, super().worker)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: OpeningTopologyRequest) -> ComputationResult:
        """
        Send OpeningTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: OpeningTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            OpeningTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- HANDOFF_THE_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                OpeningTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningTopologyDispatcherException.MSG,
                    err_code=OpeningTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- FORWARD_THE_WORK_PRODUCT_TO_THE_CALLER ---#
        solution = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(solution)

