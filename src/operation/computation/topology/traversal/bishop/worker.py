# src/operation/computation/topology/traversal/bishop/traversal.py

"""
Module: operation.computation.topology.traversal.bishop.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import DiagonalSequenceRequestBasis, VectorNodeChain, VectorNodeTree
from domain import VectorNode
from operation import TraversalTopology
from production import BishopSequenceRequestBaser
from request import BishopTopologyPermissionRequest, BishopTopologyRequest
from transit import BishopTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class BishopTopology(
    TraversalTopology[BishopTopologyRequest]
):
    """
     Role:
         -  Topology

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Bishop from a set of SequenceRequests
            built for each Diagonal.

     Attributes:
        root: VectorNode
        sequencer: DiagonalProjector
        
     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalTopology
     """
    
    def __init__(
            self,
            baser: Optional[BishopSequenceRequestBaser] | None = None,
            permitter: Optional[BishopTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            permitter: Optional[BishopTopologyPermissionDispatcher]
            baser: Optional[BishopSequenceRequestBaser]
        """
        super().__init__(
            permitter=permitter or BishopTopologyPermissionDispatcher(),
            baser=baser or BishopSequenceRequestBaser()
        )
        
        
    @property
    def baser(self) -> BishopSequenceRequestBaser:
        return cast(BishopSequenceRequestBaser, super().baser)
    
    @property
    def permitter(self) -> BishopTopologyPermissionDispatcher:
        return cast(BishopTopologyPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: BishopTopologyRequest) -> ComputationResult:
        """
        Get the next Vector using addition.

        Args:
            request: BishopTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
             BishopTopologyException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- GET_WORK_AUTHORIZATION ---#
        decision = self.permitter.execute(
            candidate=BishopTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case where the request is not authorized.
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
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        transaction_request = decision.transaction_request
        
        # Handle the case where the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=BishopTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyException.MSG,
                    err_code=BishopTopologyException.ERR_CODE,
                    ex=BishopTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BishopTopologyRequestNullException.MSG,
                        err_code=BishopTopologyRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- EXTRACT_THE_TRANSACTION_PARTICIPANTS ---#
        origin = transaction_request.origin
        baser = self.baser.execute(transaction_request)
        
        # Handle the case where sequence requests are not generated.
        if baser.is_failure:
            # Send the exception chain in the result.
            return ComputationResult.failure(
                exception=BishopTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyException.MSG,
                    err_code=BishopTopologyException.ERR_CODE,
                    ex=baser.exception,
                )
            )
        basis = cast(DiagonalSequenceRequestBasis, baser.payload)
        
        # Handle the case where the basis-set is empty.
        if basis.is_empty:
            # Send the exception chain in the result.
            return ComputationResult.failure(
                exception=BishopTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyException.MSG,
                    err_code=BishopTopologyException.ERR_CODE,
                    ex=EmptyDiagonalSequenceRequestBasisException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyDiagonalSequenceRequestBasisException.MSG,
                        err_code=EmptyDiagonalSequenceRequestBasisException.ERR_CODE,
                    ),
                )
            )
        # --- PERFORM_TRANSACTION_AND_STATE_MANAGEMENT_WORK ---#
        root = VectorNode(origin)
        tree = VectorNodeTree(root)
        
        for request in basis.items:
            sequence = self.sequencer.execute(request)
            # Handle the case where the sequence request is denied.
            if sequence.is_failure:
                # Send the exception chain in the result.
                return ComputationResult.failure(
                    exception=BishopTopologyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BishopTopologyException.MSG,
                        err_code=BishopTopologyException.ERR_CODE,
                        ex=sequence.exception,
                    )
                )
            branch = cast(VectorNodeChain, sequence.payload)
            tree.branches.append(branch)
        
        # --- Forward the work product to the caller. ---#
        return ComputationResult(tree)