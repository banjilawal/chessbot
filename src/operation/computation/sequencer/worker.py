# src/topology/generator/math.py

"""
Module: topology.generator.math
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from wheel.cli.pack import compute_tagline

from artifcat import ComputationResult
from collection import VectorNodeChain
from controller import VectorComputationController
from domain import VectorNode
from fabrication import VectorBuilder
from operation import Computer
from request import ProjectionRequest, SequencePermissionRequest, SequenceRequest
from transit import SequencePermissionDispatcher

from util import IdFactory, LoggingLevelRouter


class Sequencer(Computer[SequenceRequest]):
    """
    Role:
        -   Computation
        - Integrity Assurance

    Responsibilities:
        Define x_step and slope for getting the next vector northeast of origin.
            - x_step = -1,
            - slope = 1

    Attributes:
        vector_builder: VectorBuilder
        compute: VectorComputationController
        permitter: SequencePermissionDispatcher

    Provides:
        -   def execute(specification: Recurrence) -> ComputationResult[VectorSet]
        
    Super Class:
        Computer
    """
    
    _vector_builder: VectorBuilder
    _compute: VectorComputationController
    
    def __init__(
            self,
            vector_builder: Optional[VectorBuilder] | None = None,
            compute: Optional[VectorComputationController] | None = None,
            permitter: Optional[SequencePermissionDispatcher] | None = None,
    ):
        """
        Args:
            vector_builder: Optional[VectorBuilder]
            compute: Optional[VectorComputationController]
            permitter: Optional[SequencePermissionDispatcher]
        """
        super().__init__(permitter=permitter or SequencePermissionDispatcher())
        self._vector_builder = vector_builder or VectorBuilder()
        self._compute = compute or VectorComputationController()
    
    @property
    def vector_builder(self) -> VectorBuilder:
        return self._vector_builder
    
    @property
    def compute(self) -> VectorComputationController:
        return self._compute
    
    @property
    def permitter(self) -> SequencePermissionDispatcher:
        return cast(SequencePermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: SequenceRequest) -> ComputationResult[VectorNodeChain]:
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
            request: SequenceRequest
        Returns:
            ComputationResult[VectorChain]
        Raises:
             AxisMappingException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=SequencePermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                SequencerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequencerException.MSG,
                    err_code=SequencerException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = cast(SequenceRequest, decision.transaction_request)

        # --- Extract the transaction participants. ---#
        terminus = transaction_request.terminus
        step_function = transaction_request.step_function
        project_request = transaction_request.projection_request
        
        # --- Cast the validation product and setup for the iteration. ---#
        chain: VectorNodeChain = VectorNodeChain()
        cursor = project_request.origin

        while cursor.content != terminus:
            computation = step_function.execute(
                request=ProjectionRequest(
                    origin=cursor,
                    id=IdFactory.next_id(class_name="Request")
                )
            )
            if computation.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    SequencerException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SequencerException.MSG,
                        err_code=SequencerException.ERR_CODE,
                        mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                        ex=conputation.exception,
                    ),
                )
            size = chain.size + cursor.length
            cursor = cast(VectorNode, computation.payload)

            # --- Perform transaction and state management work. ---#
            cursor.previous = chain.head
            cursor.next = chain.tail
            chain.head.next = cursor
            chain.tail.previous = cursor
            chain.size = size
        
        # --- Forward the work product to the caller. ---#
        return ComputationResult.success(chain)