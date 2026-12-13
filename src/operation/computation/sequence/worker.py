# src/operation/computation/sequence/worker.py

"""
Module: operation.computation.sequence.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeChain
from domain import VectorNode
from microservice import VectorNodeInsertionMicroservice
from operation import Computer
from request import AppendVectorNodeRequest, ProjectionRequestCapsule, SequencePermissionRequest, SequenceRequestCapsule
from transit import SequencePermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class Sequencer(Computer[SequenceRequestCapsule]):
    """
    Role:
        -   Computation

    Responsibilities:
        1.  Insert a series of VectorNodes into a chain using a stepping function.

    Attributes:
        permitter: SequencePermissionDispatcher
        vector_node_inserter: VectorNodeInsertionMicroservice

    Provides:
        -   def execute(request: SequenceRequest) -> ComputationResult

    Super Class:
        Computer
    """
    
    _vector_node_inserter: VectorNodeInsertionMicroservice
    
    def __init__(
            self,
            permitter: Optional[SequencePermissionDispatcher] | None = None,
            vector_node_inserter: Optional[VectorNodeInsertionMicroservice] | None = None,
    ):
        """
        Args:
            permitter: Optional[SequencePermissionDispatcher]
            vector_node_inserter: Optional[VectorNodeInsertionMicroservice]
        """
        super().__init__(permitter=permitter or SequencePermissionDispatcher())
        self._vector_node_inserter = vector_node_inserter or VectorNodeInsertionMicroservice()
    
    @property
    def vector_node_inserter(self) -> VectorNodeInsertionMicroservice:
        return self._vector_node_inserter  
    
    @property
    def permitter(self) -> SequencePermissionDispatcher:
        return cast(SequencePermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: SequenceRequestCapsule) -> ComputationResult:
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
            ComputationResult[VectorNodeChain]
        Raises:
             SequencerException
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
        transaction_request = decision.transaction_request
        
        # Handle the case that the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=SequencerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequencerException.MSG,
                    err_code=SequencerException.ERR_CODE,
                    ex=SequenceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SequenceRequestNullException.MSG,
                        err_code=SequenceRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- Extract the transaction participants. ---#
        terminus = transaction_request.terminus
        step_function = transaction_request.step_function
        project_request = transaction_request.projection_request
        
        # --- Cast the validation product and setup for the iteration. ---#
        chain: VectorNodeChain = VectorNodeChain()
        cursor = project_request.origin

        while cursor.content != terminus:
            computation = step_function.execute(
                request=ProjectionRequestCapsule(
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
                        ex=computation.exception,
                    ),
                )
            # --- Append the new node to the chain. ---#
            node = cast(VectorNode, computation.payload)
            insertion = self.vector_node_inserter.execute(
                request=AppendVectorNodeRequest(
                    item=node,
                    collection=chain,
                    id=IdFactory.next_id(class_name="Request")
                )
            )
            # Handle the case that the insertion request is not granted.
            if insertion.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    SequencerException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SequencerException.MSG,
                        err_code=SequencerException.ERR_CODE,
                        ex=insertion.exception
                    ),
                )
        # --- Forward the work product to the caller. ---#
        return ComputationResult.success(chain)