# src/transit/dispatcher/computation/projection/axial/dispatcher.py

"""
Module: transit.dispatcher.computation.projection.axial.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from domain import VectorNode
from operation import AxialProjector
from request import AxialProjectionRequest
from transit import ProjectionDispatcher
from util import LoggingLevelRouter



class AxialProjectionDispatcher(ProjectionDispatcher[AxialProjectionRequest]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: AxialProjector
    Provides:
        -   def  execute(self, request: AxialProjectionRequest) -> ComputationResult

    Super Class:
        ProjectionDispatcher
    """
    
    def __init__(self, worker: Optional[AxialProjector] | None = None):
        """
        Args:
            worker: Optional[AxialProjector]
        """
        super().__init__(worker=worker or AxialProjector())
        
    @property
    def worker(self) -> AxialProjector:
        return cast(AxialProjector, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: AxialProjectionRequest) -> ComputationResult:
        """
        Send AxialProjectionComputationRequest to a worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  If the Computation result is empy send a ComputationResult.empty otherwise, send
                the success result.
        Args:
            request: AxialProjectionComputationRequest
        Result:
            ComputationResult[List[AxialProjection]]
        Raises:
            AxialProjectionDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                AxialProjectionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxialProjectionDispatcherException.MSG,
                    err_code=AxialProjectionDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNode, result.payload)
        return ComputationResult.success(value)
