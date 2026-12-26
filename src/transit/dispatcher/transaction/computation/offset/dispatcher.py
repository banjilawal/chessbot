# src/transit/dispatcher/computation/offset/dispatcher.py

"""
Module: transit.dispatcher.computation.offset.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import BatchOffsetter
from request import BatchOffsetRequest
from transit import ComputationDispatcher
from util import LoggingLevelRouter


class BatchOffsetDispatcher(
    ComputationDispatcher[
        BatchOffsetRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: BatchOffsetter
    Provides:
        -   def execute(request: BatchOffsetRequestt) -> ComputationResult

    Super Class:
        ComputationDispatcher
    """
    
    def __init__(
        self,
        worker: Optional[BatchOffsetter] | None = None,
    ):
        """
        Args:
            worker: Optional[BatchOffsetter]
        """
        super().__init__(worker=worker or BatchOffsetter())
        
    @property
    def worker(self) -> BatchOffsetter:
        return cast(BatchOffsetter, super().worker)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: BatchOffsetRequest) -> ComputationResult:
        """
        Send BatchOffsetRequestt to a worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  If the Computation result is empy send a ComputationResult.empty otherwise, send
                the success result.
        Args:
            request: BatchOffsetRequestt
        Result:
            ComputationResult[List[BatchOffset]]
        Raises:
            BatchOffsetDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- HANDOFF_THE_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                BatchOffsetDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BatchOffsetDispatcherException.MSG,
                    err_code=BatchOffsetDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- FORWARD_THE_WORK_PRODUCT_TO_THE_CALLER ---#
        solution = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(solution)
