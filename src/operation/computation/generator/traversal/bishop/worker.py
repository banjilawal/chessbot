# src/operation/computation/generator/traversal/bishop/traversal.py

"""
Module: operation.computation.generator.traversal.bishop.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeChain, VectorNodeTree
from domain import VectorNode
from operation import TraversalTopology
from production import BishopSequenceRequestTupler
from request import (
    BishopTopologyPermissionRequest,
    BishopTopologyRequest,
    NortheastSequenceRequest,
)
from space import NortheastDiagonal, NorthwestDiagonal
from transit import BishopTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class BishopTopology(
    TraversalTopology[BishopTopologyRequest]
):
    """
     Role:
         -  Generator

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
            request_tupler: Optional[BishopSequenceRequestTupler] | None = None,
            permitter: Optional[BishopTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            permitter: Optional[BishopTopologyPermissionDispatcher]
            request_tupler: Optional[BishopSequenceRequestTupler]
        """
        super().__init__(
            permitter=permitter or BishopTopologyPermissionDispatcher(),
            request_tupler=request_tupler or BishopSequenceRequestTupler()
        )
        
        
    @property
    def request_tupler(self) -> BishopSequenceRequestTupler:
        return cast(BishopSequenceRequestTupler, super().request_tupler)
    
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
        transaction_request = decision.transaction_request
        
        # Handle the case that the transaction_request is null.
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
        # --- Extract the transaction participants. ---#
        origin = transaction_request.origin
        root = VectorNode(origin)
        tree = VectorNodeTree(root)
        tupler = self.request_tupler.execute(transaction_request)
        
        # Handle the case where sequence requests are not generated.
        if tupler.is_failure:
            # Send the exception chain in the result.
            return ComputationResult.failure(
                exception=BishopTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyException.MSG,
                    err_code=BishopTopologyException.ERR_CODE,
                    ex=tupler.exception,
                )
            )
        requests = cast(Tuple[])
        
        # --- Perform transaction and state management work. ---#
    
        for
        northeast_sequence_request = NortheastSequenceRequest(
            space=NortheastDiagonal(origin),
            id=IdFactory.next_id(class_name="Request")
        )
        
        # Acquire the northeast diagonal chain.
        northeast_result = self.sequencer.execute(
            request=N
        )
        # Handle the case where the northeast sequence request is denied.
        if northeast_result.is_failure:
            # Send the exception chain in the result.
            return ComputationResult.failure(
                exception=BishopTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyException.MSG,
                    err_code=BishopTopologyException.ERR_CODE,
                    ex=northeast_result.exception,
                )
            )
        # Acquire the northwest diagonal chain.
        northwest_result = self.sequencer.execute(
            request=NorthwestSequenceRequest(
                space=NorthwestDiagonal(origin),
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case where the northwest sequence request is denied.
        if northwest_result.is_failure:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=BishopTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyException.MSG,
                    err_code=BishopTopologyException.ERR_CODE,
                    ex=nortwest_result.exception,
                )
            )
        # --- Extract the VectorNodeTree Components. ---#
        root = VectorNode(origin)
        northeast = cast(VectorNodeChain, northeast_result.payload)
        northwest = cast(VectorNodeChain, northwest_result.payload)
        
        # --- Create the Tree. ---#
        tree = VectorNodeTree(root=root)
        tree.branches.append(northeast)
        tree.branches.append(northwest)
        
        # --- Forward the work product to the caller. ---#
        return ComputationResult(tree)