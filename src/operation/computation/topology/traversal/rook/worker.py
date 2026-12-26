# src/operation/computation/topology/traversal/rook/traversal.py

"""
Module: operation.computation.topology.traversal.rook.worker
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
from production import RookSequenceRequestBaser
from request import RookTopologyPermissionRequest, RookTopologyRequest
from transit import RookTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class RookTopology(
    TraversalTopology[
        RookTopologyRequest
    ]
):
    """
     Role:
         -  Topology

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Rook from a set of SequenceRequests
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
            baser: Optional[RookSequenceRequestBaser] | None = None,
            permitter: Optional[RookTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            permitter: Optional[RookTopologyPermissionDispatcher]
            baser: Optional[RookSequenceRequestBaser]
        """
        super().__init__(
            permitter=permitter or RookTopologyPermissionDispatcher(),
            baser=baser or RookSequenceRequestBaser()
        )
        
        
    @property
    def baser(self) -> RookSequenceRequestBaser:
        return cast(RookSequenceRequestBaser, super().baser)
    
    @property
    def permitter(self) -> RookTopologyPermissionDispatcher:
        return cast(RookTopologyPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: RookTopologyRequest) -> ComputationResult:
        """
        Get the next Vector using addition.

        Args:
            request: RookTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
             RookTopologyException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- GET_WORK_AUTHORIZATION ---#
        decision = self.permitter.execute(
            candidate=RookTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case where the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                RookTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTopologyException.MSG,
                    err_code=RookTopologyException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        transaction_request = decision.transaction_request
        
        # Handle the case where the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=RookTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTopologyException.MSG,
                    err_code=RookTopologyException.ERR_CODE,
                    ex=RookTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=RookTopologyRequestNullException.MSG,
                        err_code=RookTopologyRequestNullException.ERR_CODE,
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
                exception=RookTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTopologyException.MSG,
                    err_code=RookTopologyException.ERR_CODE,
                    ex=baser.exception,
                )
            )
        basis = cast(DiagonalSequenceRequestBasis, baser.payload)
        
        # Handle the case where the basis-set is empty.
        if basis.is_empty:
            # Send the exception chain in the result.
            return ComputationResult.failure(
                exception=RookTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RookTopologyException.MSG,
                    err_code=RookTopologyException.ERR_CODE,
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
                    exception=RookTopologyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=RookTopologyException.MSG,
                        err_code=RookTopologyException.ERR_CODE,
                        ex=sequence.exception,
                    )
                )
            branch = cast(VectorNodeChain, sequence.payload)
            tree.branches.append(branch)
        
        # --- Forward the work product to the caller. ---#
        return ComputationResult(tree)