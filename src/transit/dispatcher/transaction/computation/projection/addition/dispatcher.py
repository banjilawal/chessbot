# src/transit/dispatcher/computation/projection/dispatcher.py

"""
Module: transit.dispatcher.computation.projection.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from domain import Projection
from operation import ProjectionAddition
from request import ProjectionAdditionRequest
from transit import ProjectionDispatcher
from util import LoggingLevelRouter



class ProjectionAdditionDispatcher(ProjectionDispatcher[ProjectionAdditionRequest]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: ProjectionAdder
    Provides:
        -   def  execute(self, request: ProjectionAdditionRequest) -> ComputationResult

    Super Class:
        ComputationDispatcher
    """
    
    def __init__(self, worker: Optional[ProjectionAddition] | None = None):
        """
        Args:
            worker: Optional[ProjectionAdder]
        """
        super().__init__(worker=worker or ProjectionAddition())
        
    @property
    def worker(self) -> ProjectionAddition:
        return cast(ProjectionAddition, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: ProjectionAdditionRequest) -> ComputationResult:
        """
        Send ProjectionAdditionComputationRequest to a worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  If the computation result is empy send a ComputationResult.empty otherwise, send
                the success result.
        Args:
            request: ProjectionAdditionComputationRequest
        Result:
            ComputationResult[List[ProjectionAddition]]
        Raises:
            ProjectionAdditionDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                ProjectionAdditionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ProjectionAdditionDispatcherException.MSG,
                    err_code=ProjectionAdditionDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work addition to the caller. ---#
        value = cast(Projection, result.payload)
        return ComputationResult.success(value)
