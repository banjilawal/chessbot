# src/operation/computation/topology/traversal/queen/worker.py

"""
Module: operation.computation.topology.traversal.queen.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult, MethodResultType
from collection import VectorNodeTree
from operation import TraversalTopology
from request import QueenTopologyPermissionRequest, QueenTopologyRequest, TreeRequest
from transit import QueenTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class QueenTopology(TraversalTopology[QueenTopologyRequest]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a QueenTopologyRequest

    Attributes:
        permitter: QueenTopologyPermissionDispatcher
        
    Provides:
        -   def execute(request: QueenTopologyRequest) -> ComputationResult[VectorTree]

    Super Class:
        TraversalTopologyComputer
    """
    
    def __init__(
            self,
            permitter: Optional[QueenTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            Optional[QueenTopologyPermissionDispatcher]
        """
        super().__init__(permitter=permitter or QueenTopologyPermissionDispatcher())
    
    @property
    def permitter(self) -> QueenTopologyPermissionDispatcher:
        return cast(QueenTopologyPermissionDispatcher, super().permitter)
    

    @LoggingLevelRouter.monitor
    def execute(self, request: QueenTopologyRequest) -> ComputationResult:
        """
        Generate the set of vectors in a Queen's traversal basis.

        Action:
            1.  Send an exception chain in the ComputationResult if either.
                    - The recurrence_table fails a validation check,
                    - A computation fails.
            2.  Otherwise, send the solutions in the success result.
        Args:
             request: TraversalTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
            QueenTopologyException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=QueenTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                QueenTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyException.MSG,
                    err_code=QueenTopologyException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = cast(QueenTopologyRequest, decision.transaction_request)
        
        # --- Extract the transaction participants. ---#
        root = transaction_request.root
        sequence_requests = transaction_request.sequence_requests
        
        # --- Perform transaction and state management work. ---#
        computation = self.tree_computer.execute(
            request=TreeRequest(
                root=root,
                sequence_requests=sequence_requests,
                id=IdFactory.next_id(class_name="Request"),
            )
        )
        if computation.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                QueenTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyException.MSG,
                    err_code=QueenTopologyException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=computation.exception,
                ),
            )
        # --- Send the work product. ---#
        tree = cast(VectorNodeTree, computation.payload)
        return ComputationResult.success(tree)