# src/operation/computation/projection/quadrant/worker.py

"""
Module: operation.computation.projection.quadrant.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import ComputationResult
from domain import Vector, VectorBlueprint, VectorNode
from operation import SpaceProjector
from request import QuadrantProjectionPermissionRequest, QuadrantProjectionRequest, VectorBuildRequest
from transit import VectorCarrier
from util import IdFactory, LoggingLevelRouter


class QuadrantProjector(SpaceProjector[QuadrantProjectionRequest]):
    """
    Role:
        -   Computation

    Responsibilities:
        1.  Compute the next VectorNode from a source in the Quadrant in the direction of travel.

    Attributes:
        slope: int
        x_step: int

    Provides:
        def next(self, vector: Vector) -> ComputationResult

    Super Class:
        SpaceNodeStepper
    """
    _slope: int
    _x_step: int

    
    def __init__(self, slope:int, x_step: int,):
        """
        Args:
            slope: int
            x_step: int
        """
        super().__init__()
        self._slope = slope
        self._x_step = x_step
        
    @property
    def slope(self) -> int:
        return self._slope
    
    @property
    def x_step(self) -> int:
        return self._x_step

    @LoggingLevelRouter.monitor
    def execute(self, request: QuadrantProjectionRequest) -> ComputationResult:
        """
        Get the next Vector using a linear function.

        Action:
            1.  Set
                    x_next = x_current + x_step
                    y_next = (2 * slope * y_current) + slope
            2.  If VectorBuilder cannot create a safe Vector from x_next, y_next, send
                an exception chain in the ComputationResult.
            3.  Otherwise, cast the build product, then send in the success result.
        Args:
            request: QuadrantProjectionRequest
        Returns:
            ComputationResult[VectrNode]
        Raises:
             QuadrantProjectorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=QuadrantProjectionPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                QuadrantProjectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectorException.MSG,
                    err_code=QuadrantProjectorException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the approved request for processing. ---#
        transaction_request = decision.transaction_request
        
        # Handle the case that the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=QuadrantNodeProjectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantNodeProjectorException.MSG,
                    err_code=QuadrantNodeProjectorException.ERR_CODE,
                    ex=QuadrantNodeProjectorRequestNullException()
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = decision.transaction_request

        # --- Extract the transaction participants. ---#
        previous = transaction_request.
        u = previous.content
        
        if u is None:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                QuadrantProjectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectorException.MSG,
                    err_code=QuadrantProjectorException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=VectorNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNullException.MSG,
                        err_code=VectorNullException.ERR_CODE,
                        mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ),
                ),
            )
        # --- Perform transaction and state management work. ---#
        x = u.x + self.x_step
        y = (2 * u.y * self.slope) + self.slope
        
        build = self.vector_builder.execute(
            request=VectorBuildRequest(
                item=VectorCarrier(blueprint=VectorBlueprint(x=x, y=y)),
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the build is not successful.
        if build.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                QuadrantProjectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectorException.MSG,
                    err_code=QuadrantProjectorException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=build.exception,
                ),
            )
        v = cast(Vector, build.payload)
        node = VectorNode(content=v, previous=previous)
        previous.next = node
        # --- Forward the work product to the caller. ---#
        return ComputationResult.success(node)