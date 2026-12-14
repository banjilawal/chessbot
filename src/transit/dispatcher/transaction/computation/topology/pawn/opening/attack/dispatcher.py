# src/transit/dispatcher/computation/topology/pawn/opening/attack/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.pawn.opening.attack.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import OpeningAttackTopology
from request import OpeningAttackTopologyRequest
from transit import OpeningTopologyDispatcher
from util import LoggingLevelRouter



class OpeningAttackTopologyDispatcher(
    OpeningTopologyDispatcher[OpeningAttackTopologyRequest]
):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: OpeningAttackTopology
        
    Provides:
        -   def  execute(self, request: OpeningAttackTopologyRequest) -> ComputationResult

    Super Class:
        OpeningTopologyDispatcher
    """
    
    def __init__(self, worker: Optional[OpeningAttackTopology] | None = None):
        """
        Args:
            worker: Optional[OpeningAttackTopology]
        """
        super().__init__(worker=worker or OpeningAttackTopology())
        
    @property
    def worker(self) -> OpeningAttackTopology:
        return cast(OpeningAttackTopology, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: OpeningAttackTopologyRequest) -> ComputationResult:
        """
        Send OpeningAttackTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: OpeningAttackTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            OpeningAttackTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                OpeningAttackTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningAttackTopologyDispatcherException.MSG,
                    err_code=OpeningAttackTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(value)
