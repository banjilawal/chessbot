# src/transit/dispatcher/computation/projection/axis/dispatcher.py

"""
Module: transit.dispatcher.computation.projection.axis.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from domain import VectorNode
from operation import AxisProjector
from request import AxisProjectionRequest
from transit import ProjectionDispatcher
from util import LoggingLevelRouter



class AxisProjectionDispatcher(ProjectionDispatcher[AxisProjectionRequest]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: AxisProjector
    Provides:
        -   def  execute(self, request: AxisProjectionRequest) -> ComputationResult

    Super Class:
        ProjectionDispatcher
    """
    
    def __init__(self, worker: Optional[AxisProjector] | None = None):
        """
        Args:
            worker: Optional[AxisProjector]
        """
        super().__init__(worker=worker or AxisProjector())
        
    @property
    def worker(self) -> AxisProjector:
        return cast(AxisProjector, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: AxisProjectionRequest) -> ComputationResult:
        """
        Send AxisProjectionComputationRequest to a worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  If the computation result is empy send a ComputationResult.empty otherwise, send
                the success result.
        Args:
            request: AxisProjectionComputationRequest
        Result:
            ComputationResult[List[AxisProjection]]
        Raises:
            AxisProjectionDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                AxisProjectionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionDispatcherException.MSG,
                    err_code=AxisProjectionDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNode, result.payload)
        return ComputationResult.success(value)
