# src/operation/computation/projection/quadrant/worker.py

"""
Module: operation.computation.projection.quadrant.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from domain import Vector, VectorBlueprint, VectorNode
from err import VectorNullException
from operation import SpaceProjector
from request import (
    QuadrantProjectionPermissionRequest, QuadrantProjectionRequest, VectorBuildRequest
)
from transit import VectorCarrier
from util import IdFactory, LoggingLevelRouter


class QuadrantProjector(SpaceProjector[QuadrantProjectionRequest]):
    """
    Role:
        -   Computation
        
    Background:
        1.  Consider the diagonal series: p_1(0,0), p_2(1,1), p_3(2,2), ., p_n(n,n). For any
                p_i, y_i = x_i.
            We want to find some invariant only in terms of x that gives us all the ys.
        2.`Let us consider x in non-negative integers, {0, 1, 2,3,.,n} we know that
                x_i <= x_j < x_n.
        3.`The start of the X quadrantProjection is
                X_0 = 0,
                X_1 = 1,
                x_2 = 2
                x_3 = 3
           Which reveals: x_j = x_i + (j-i) But we want to express only in terms of x and
           restrict that i < j
                when i = 0, xo = x
                x_i = x_(i-1) + 1
        5.  Since x_i = y_i, we can express the series in terms of x_(i-i)
                y_i = (x_(i-1) + x_step) + x_(i-1)
                y_i = 2x_(i-1)
        6.  In NortheastQuadrant where:
                -   x>0, y>0, x_step = 1.
        7.  In NorthwestQuadrant where:
                -   x<0, y>0,x_step = -1.
        8   In SouthwestQuadrant where:
                -   x<0, y<0 ,x_step = 1.
        8.  So for each quadrant we change the slope.

    Responsibilities:
        1.  Get the next vector, V, after U in Quadrant Space, by addition of a delta_vector
                - V.x = U.x + delta.x
                - V.y = U.x + delta.y

    Attributes:
        permitter: QuadrantProjectionPermissionDispatcher

    Provides:
        def execute(request: QuadrantProjectionRequest) -> ComputationResult

    Super Class:
        SpaceProjector
    """
    
    def __init__(
            self,
            permitter: Optional[QuadrantProjectionPermissionDispatcher] | None = None,
    ):
        """
        Args:
        """
        super().__init__(permitter=permitter or QuadrantProjectionPermissionDispatcher())
        
    @property
    def permitter(self) -> QuadrantProjectionPermissionDispatcher:
        return cast(QuadrantProjectionPermissionDispatcher, super().permitter)

    @LoggingLevelRouter.monitor
    def execute(self, request: QuadrantProjectionRequest) -> ComputationResult:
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
            request: QuadrantProjectionRequest
        Returns:
            ComputationResult[VectorNode]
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
        # --- Extract the requests for additional processing. ---#
        transaction_request =  decision.transaction_request
        
        # Handle the case that the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=QuadrantProjectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectorException.MSG,
                    err_code=QuadrantProjectorException.ERR_CODE,
                    ex=QuadrantProjectionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QuadrantProjectionRequestNullException.MSG,
                        err_code=QuadrantProjectionRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- Extract the transaction participants. ---#
        origin = transaction_request.origin
        slope = transaction_request.slope
        x_step = transaction_request.x_step
        u = origin.content
        
        # Handle the case that the origin is empty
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
                        err_code=VectorNullExceptionERR_CODE,
                    )
                )
            )
        # --- Perform transaction and state management work. ---#
        x = u.x + x_step
        y = (2 * u.y * slope) + slope
        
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
        node = VectorNode()
        # --- Set the order between node and origin. ---#
        if (v.x >= u.x and v.y >= u.y) or (v.x >= u.x and v.y < u.y):
            node = VectorNode(content=v, previous=origin)
            origin.next = node
        if (v.x < u.x and v.y < u.x) or (v.x < u.x and v.y >= u.y):
            node = VectorNode(content=v, next=origin)
            origin.previous = node
            
        # --- Forward the work product to the caller. ---#
        return ComputationResult.success(node)