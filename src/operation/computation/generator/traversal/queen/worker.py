# src/operation/computation/generator/traversal/queen/traversal.py

"""
Module: operation.computation.generator.traversal.queen.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import SequenceRequestBasis, VectorNodeChain, VectorNodeTree
from domain import VectorNode
from operation import TraversalTopology
from production import QueenSequenceRequestTupler
from request import QueenTopologyPermissionRequest, QueenTopologyRequest
from transit import QueenTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class QueenTopology(
    TraversalTopology[QueenTopologyRequest]
):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Queen from a set of SequenceRequests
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
            request_tupler: Optional[QueenSequenceRequestTupler] | None = None,
            permitter: Optional[QueenTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            permitter: Optional[QueenTopologyPermissionDispatcher]
            request_tupler: Optional[QueenSequenceRequestTupler]
        """
        super().__init__(
            permitter=permitter or QueenTopologyPermissionDispatcher(),
            request_tupler=request_tupler or QueenSequenceRequestTupler()
        )
        
        
    @property
    def request_tupler(self) -> QueenSequenceRequestTupler:
        return cast(QueenSequenceRequestTupler, super().request_tupler)
    
    @property
    def permitter(self) -> QueenTopologyPermissionDispatcher:
        return cast(QueenTopologyPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: QueenTopologyRequest) -> ComputationResult:
        """
        Get the next Vector using addition.

        Args:
            request: QueenTopologyRequest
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
        transaction_request = decision.transaction_request
        
        # Handle the case that the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=QueenTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyException.MSG,
                    err_code=QueenTopologyException.ERR_CODE,
                    ex=QueenTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QueenTopologyRequestNullException.MSG,
                        err_code=QueenTopologyRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- Extract the transaction participants. ---#
        origin = transaction_request.origin
        tupler = self.request_tupler.execute(transaction_request)
        
        # Handle the case where sequence requests are not generated.
        if tupler.is_failure:
            # Send the exception chain in the result.
            return ComputationResult.failure(
                exception=QueenTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyException.MSG,
                    err_code=QueenTopologyException.ERR_CODE,
                    ex=tupler.exception,
                )
            )
        basis = cast(SequenceRequestBasis, tupler.payload)
        
        # Handle the case where the basis-set is empty.
        if basis.is_empty:
            # Send the exception chain in the result.
            return ComputationResult.failure(
                exception=QueenTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyException.MSG,
                    err_code=QueenTopologyException.ERR_CODE,
                    ex=EmptyDiagonalSequenceRequestBasisException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyDiagonalSequenceRequestBasisException.MSG,
                        err_code=EmptyDiagonalSequenceRequestBasisException.ERR_CODE,
                    ),
                )
            )
        # --- Perform transaction and state management work. ---#
        root = VectorNode(origin)
        tree = VectorNodeTree(root)
        
        for request in basis.items:
            sequence = self.sequencer.execute(request)
            # Handle the case where the sequence request is denied.
            if sequence.is_failure:
                # Send the exception chain in the result.
                return ComputationResult.failure(
                    exception=QueenTopologyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QueenTopologyException.MSG,
                        err_code=QueenTopologyException.ERR_CODE,
                        ex=sequence.exception,
                    )
                )
            branch = cast(VectorNodeChain, sequence.payload)
            tree.branches.append(branch)
        
        # --- Forward the work product to the caller. ---#
        return ComputationResult(tree)