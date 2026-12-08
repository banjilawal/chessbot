# src/operation/computation/projection/axis/worker.py

"""
Module: operation.computation.projection.axis.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from domain import Vector, VectorNode
from operation import SpaceProjector
from request import AxisProjectionPermissionRequest, AxisProjectionRequest, VectorAdditionRequest
from transit import AxisProjectionPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class AxisProjector(SpaceProjector[AxisProjectionRequest]):
    """
    Role:
        -   Computation
        
    Background:
        1.  The perpendicular domain is defined by relations in the Cartesian plane.
        2.  The X-Plane:
                -   Given a range of ith-points where i = [0 < i < N] and for some c:
                        -   p_i = p(x_(i-1), y_c)) = p(x_i, y_i)
                -   These are points north and south of  p_c
        3.  The Y-Plane:
                -   Given a range of ith-points where i = [0 < i < N] and for some c:
                        -   p_i = p(x_c, y_(i-1) + 1) = p(x_i, y_i)
                -   These are points north and south of  p_c
        4.  We can get the span by iterating over the quadrants with the in the
            range [0, BOARD_DIMENSION - 1]

    Responsibilities:
        1.  Get the next vector, V, after U in Axis Space, by addition of a delta_vector
                - V.x = U.x + delta.x
                - V.y = U.x + delta.y

    Attributes:
        permitter: AxisProjectionPermissionDispatcher

    Provides:
        def execute(request: AxisProjectionRequest) -> ComputationResult

    Super Class:
        SpaceProjector
    """
    
    def __init__(
            self,
            permitter: Optional[AxisProjectionPermissionDispatcher] | None = None,
    ):
        """
        Args:
            permitter: Optional[AxisProjectionPermissionDispatcher]
        """
        super().__init__(permitter=permitter or AxisProjectionPermissionDispatcher())
        
    @property
    def permitter(self) -> AxisProjectionPermissionDispatcher:
        return cast(AxisProjectionPermissionDispatcher, super().permitter)

    @LoggingLevelRouter.monitor
    def execute(self, request: AxisProjectionRequest) -> ComputationResult:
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
            request: AxisProjectionRequest
        Returns:
            ComputationResult[VectorNode]
        Raises:
             AxisProjectorException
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
                AxisProjectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectorException.MSG,
                    err_code=AxisProjectorException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = decision.transaction_request
        
        # Handle the case that the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=QuadrantProjectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectorException.MSG,
                    err_code=QuadrantProjectorException.ERR_CODE,
                    ex=QuadrantRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QuadrantRequestNullException.MSG,
                        err_code=QuadrantRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- Extract the transaction participants. ---#
        origin = transaction_request.origin
        delta = transaction_request.delta
        u = origin.content
        
        # Handle the case that the origin is empty
        if u is None:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                AxisProjectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectorException.MSG,
                    err_code=AxisProjectorException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=VectorNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNullException.MSG,
                        err_code=VectorNullExceptionERR_CODE,
                    )
                )
            )
        # --- Perform transaction and state management work. ---#
        computation = self.compute.addition.execute(
            request=VectorAdditionRequest(
                u=u,
                v=delta,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not granted.
        if computation.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                AxisProjectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectorException.MSG,
                    err_code=AxisProjectorException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=computation.exception,
                ),
            )
        v = cast(Vector, computation.payload)
        node = VectorNode()
        # --- Set the order between node and origin ---#
        if (delta.x >= 0 and delta.y == 0) or (delta.x == 0 and delta.y >= 0):
            node = VectorNode(content=v, previous=origin)
            origin.next = node
        if (delta.x < 0 and delta.y == 0 )or (delta.x == 0 and delta.y < 0):
            node = VectorNode(content=v, next=origin)
            origin.previous = node
            
        # --- Forward the work product to the caller. ---#
        return ComputationResult.success(node)