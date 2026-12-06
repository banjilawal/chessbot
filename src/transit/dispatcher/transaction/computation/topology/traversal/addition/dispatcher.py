# src/transit/dispatcher/computation/topology/traversal/addition/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.traversal.addition.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from domain import Topology
from operation import TopologyAddition
from request import TopologyAdditionRequest
from transit import TraversalTopologyDispatcher
from util import LoggingLevelRouter



class TopologyAdditionDispatcher(TraversalTopologyDispatcher[TopologyAdditionRequest]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: TopologyAdder
    Provides:
        -   def  execute(self, request: TopologyAdditionRequest) -> ComputationResult

    Super Class:
        TopologyDispatcher
    """
    
    def __init__(self, worker: Optional[TopologyAddition] | None = None):
        """
        Args:
            worker: Optional[TopologyAdder]
        """
        super().__init__(worker=worker or TopologyAddition())
        
    @property
    def worker(self) -> TopologyAddition:
        return cast(TopologyAddition, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: TopologyAdditionRequest) -> ComputationResult:
        """
        Send TopologyAdditionComputationRequest to a worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  If the computation result is empy send a ComputationResult.empty otherwise, send
                the success result.
        Args:
            request: TopologyAdditionComputationRequest
        Result:
            ComputationResult[List[TopologyAddition]]
        Raises:
            TopologyAdditionDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                TopologyAdditionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TopologyAdditionDispatcherException.MSG,
                    err_code=TopologyAdditionDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(Topology, result.payload)
        return ComputationResult.success(value)
