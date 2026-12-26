# src/transit/dispatcher/computation/vector/addition/dispatcher.py

"""
Module: transit.dispatcher.computation.vector.addition.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from domain import Vector
from operation import VectorAddition
from request import VectorAdditionRequest
from transit import VectorDispatcher
from util import LoggingLevelRouter

class VectorAdditionDispatcher(
    VectorDispatcher[
        VectorAdditionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: VectorAdder
    Provides:
        -   def execute(request: VectorAdditionRequest) -> ComputationResult

    Super Class:
        ComputationDispatcher
    """
    
    def __init__(
        self,
        worker: Optional[VectorAddition] | None = None,
    ):
        """
        Args:
            worker: Optional[VectorAdder]
        """
        super().__init__(worker=worker or VectorAddition())
        
    @property
    def worker(self) -> VectorAddition:
        return cast(VectorAddition, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: VectorAdditionRequest) -> ComputationResult:
        """
        Send VectorAdditionComputationRequest to a worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  If the Computation result is empy send a ComputationResult.empty otherwise, send
                the success result.
        Args:
            request: VectorAdditionComputationRequest
        Result:
            ComputationResult[List[VectorAddition]]
        Raises:
            VectorAdditionDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- HANDOFF_THE_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                VectorAdditionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorAdditionDispatcherException.MSG,
                    err_code=VectorAdditionDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- FORWARD_THE_WORK_PRODUCT_TO_THE_CALLER ---#
        solution = cast(Vector, result.payload)
        return ComputationResult.success(solution)
