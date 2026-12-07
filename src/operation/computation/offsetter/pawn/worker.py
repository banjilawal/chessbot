# src/operation/computation/pawnOffsetter/pawn/worker.py

"""
Module: operation.computation.pawnOffsetter.pawn.pawn
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeChain, VectorNodeTree
from controller import VectorComputationController
from operation import Computer
from operation.computation.offsetter import Offsetter
from request import OffsetTopologyPermissionRequest, PawnTopologyRequest
from transit import OffsetTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class PawnOffsetter(Computer[PawnTopologyRequest]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a ComputationRequest

    Attributes:
        compute: VectorComputationController
        vector_node_inserter: VectorNodeInsertionMicroservice
        permitter: OffsetTopologyPermissionDispatcher
        
    Provides:
        -   def execute(request: OffsetTopologyRequest) -> ComputationResult

    Super Class:
        Computer
    """
    _offsetter: Offsetter
    
    def __init__(
            self,
            offsetter: Optional[Offsetter] | None = None,
    ):
        """
        Args:
            offsetter: Optional[Offsetter]
            permitter: Optional[OffsetTopologyPermissionDispatcher]
        """
        super().__init__(permitter=offsetter or OffsetTopologyPermissionDispatcher())
        self._offsetter = offsetter or Offsetter()
    
    @property
    def offsetter(self) -> Offsetter:
        return self._offsetter

    @property
    def permitter(self) -> OffsetTopologyPermissionDispatcher:
        return cast(OffsetTopologyPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: PawnTopologyRequest) -> ComputationResult:
        """
        Generate a VectorNodeTree.

        Action:
            1.  Send an exception chain in the ComputationResult if either the request
                is not authorized.
            2.  If any of the following occur while the iterating through the request.offsets,
                send an exception chain in the ComputationResult.
                    -   Adding the offset_vector to the root_node.vector fails.
                    -   The node created from terminal_vector cannot be inserted into the current
                        VectorNodeChain.
            3.  Otherwise, append the current vector_node_chain into the branches.
            4.  After the iteration, send the solution in the success result.
        Args:
             request: OffsetTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
            PawnOffsetterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=OffsetTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                PawnOffsetterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnOffsetterException.MSG,
                    err_code=PawnOffsetterException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = cast(PawnTopologyRequest, decision.transaction_request)
        
        computation = self._offsetter.execute(request=transaction_request)
        # Handle the case that the addition request is not granted.
        if computation.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                PawnOffsetterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnOffsetterException.MSG,
                    err_code=PawnOffsetterException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=computation.exception
                ),
            )
        pawn_node_tree = cast(VectorNodeTree, computation.payload)
        for branch in pawn_node_tree.branches:
            # --- Turn the pawn_chain into a singly linked list. ---#
            cursor = branch.head
            iterator = branch.iterator
            while iterator.has_next:
                cursor.previous = None
                cursor = iterator.next
        # --- Send the work product. ---#
        return ComputationResult.success(pawn_node_tree)