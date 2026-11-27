# src/operation/computation/projection/step/axis/worker.py

"""
Module: operation.computation.projection.step.axis.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar, cast

from domain import Vector, VectorNode
from err import AxisNodeStepperException, VectorNullException

from artifcat import ComputationResult, MethodResultType
from operation import SpaceNodeStepper
from request import AxisProjectionPermissionRequest, AxisProjectionRequest, VectorAdditionRequest
from util import IdFactory, LoggingLevelRouter

T = TypeVar("T", bound="AxisProjectionRequest")

class AxisNodeStepper(SpaceNodeStepper[T], Generic[T]):
    """
    Role:
        - Computation

    Responsibilities:
        1.  Get the next vector, V, after U in Axis Space, by addition of a delta_vector
                - V.x = U.x + delta.x
                - V.y = U.x + delta.y

    Attributes:
        delta: Vector

    Provides:
        def execute(request: AxisMappingRequest) -> ComputationResult[Vector]

    Super Class:
        AxisNodeStepper
    """
    _delta: Vector
    
    def __init__(self, delta: Vector):
        """
        Args:
            delta: Vector
        """
        super().__init__()
        self._delta = delta
        
    @property
    def delta(self) -> Vector:
        return self.delta

    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult[VectorNode]:
        """
        Get the next Vector using addition.

        Action:
            1.  Set
                    x_next = x_current + x_step
                    y_next = (2 * slope * y_current) + slope
            2.  If VectorBuilder cannot create a safe Vector from x_next, y_next, send
                an exception chain in the ComputationResult.
            3.  Otherwise, cast the build product, then send in the success result.
        Args:
            request: AxisMappingRequest
        Returns:
            ComputationResult[Vector]
        Raises:
             AxisNodeStepperException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=AxisProjectionPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                AxisNodeStepperException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisNodeStepperException.MSG,
                    err_code=AxisNodeStepperException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = cast(AxisProjectionRequest, decision.transaction_request)
        
        # --- Extract the transaction participants. ---#
        previous = transaction_request.projection
        u = previous.content
        
        if u is None:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                AxisNodeStepperException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisNodeStepperException.MSG,
                    err_code=AxisNodeStepperException.ERR_CODE,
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
        computation = self.compute.addition.execute(
            request=VectorAdditionRequest(
                u=u,
                v=self.delta,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not granted.
        if computation.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                AxisNodeStepperException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisNodeStepperException.MSG,
                    err_code=AxisNodeStepperException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=computation.exception,
                ),
            )
        v = cast(Vector, computation.payload)
        node = VectorNode(content=v, previous=previous)
        previous.next = node
        # --- Forward the work product to the caller. ---#
        return ComputationResult.success(node)