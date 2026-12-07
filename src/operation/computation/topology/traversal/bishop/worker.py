# src/operation/computation/topology/traversal/bishop/worker.py

"""
Module: operation.computation.topology.traversal.bishop.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import List, Optional, cast

from artifcat import ComputationResult, MethodResultType
from collection import VectorNodeChain, VectorNodeTree
from operation import TraversalTopology
from operation.computation.tree.worker import TreeComputer
from request import BishopTopologyPermissionRequest, BishopTopologyRequest, TreeRequest
from transit import BishopTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class BishopTopology(TraversalTopology[BishopTopologyRequest]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a BishopTopologyRequest

    Attributes:
        permitter: BishopTopologyPermissionDispatcher
        
    Provides:
        -   def execute(request: BishopTopologyRequest) -> ComputationResult[VectorTree]

    Super Class:
        TraversalTopologyComputer
    """
    
    def __init__(
            self,
            permitter: Optional[BishopTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            Optional[BishopTopologyPermissionDispatcher]
        """
        super().__init__(permitter=permitter or BishopTopologyPermissionDispatcher())
    
    @property
    def permitter(self) -> BishopTopologyPermissionDispatcher:
        return cast(BishopTopologyPermissionDispatcher, super().permitter)
    

    @LoggingLevelRouter.monitor
    def execute(self, request: BishopTopologyRequest) -> ComputationResult[VectorNodeTree]:
        """
        Generate the set of vectors in a Bishop's traversal basis.

        Action:
            1.  Send an exception chain in the ComputationResult if either.
                    - The recurrence_table fails a validation check,
                    - A computation fails.
            2.  Otherwise, send the solutions in the success result.
        Args:
             request: TraversalTopologyRequest
        Returns:
            ComputationResult[List[VectorSet]]
        Raises:
            BishopBasisGeneratorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=BishopTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                BishopTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyException.MSG,
                    err_code=BishopTopologyException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = cast(BishopTopologyRequest, decision.transaction_request)
        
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
                BishopTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyException.MSG,
                    err_code=BishopTopologyException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=computation.exception,
                ),
            )
        tree = cast(VectorNodeTree, computation.payload)
        # --- Send the work product. ---#
        return ComputationResult.success(tree)