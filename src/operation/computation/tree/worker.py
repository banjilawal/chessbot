# src/operation/computation/tree/orker.py

"""
Module: operation.computation.tree.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import List, Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeChain, VectorNodeTree
from operation import Computer, Sequencer
from request import SequenceTreeRequest
from util import IdFactory, LoggingLevelRouter


class Tree(Computer[SequenceTreeRequest]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a ComputationRequest

    Attributes:
        permitter: TreePermissionDispatcher
        
    Provides:
        -   def execute(request: request: SequenceTreeRequest) -> ComputationResult

    Super Class:
        Computer
    """
    _sequencer: Sequencer
    
    def __init__(
            self,
            sequencer: Optional[Sequencer] | None = None,
            permitter: Optional[TreePermissionDispatcher] | None = None
    ):
        """
        Args:
            sequencer: Optional[Sequencer]
            permitter: Optional[TreePermissionDispatcher]
        """
        super().__init__(permitter=permitter or TreePermissionDispatcher())
        self._sequencer = sequencer or Sequencer()
        
    @property
    def sequencer(self) -> Sequencer:
        return self._sequencer
    
    @property
    def permitter(self) -> TreePermissionDispatcher:
        return cast(TreePermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: SequenceTreeRequest) -> ComputationResult:
        """
        Generate the set of vectors in a Rook's traversal basis.

        Action:
            1.  Send an exception chain in the ComputationResult if either.
                    - The recurrence_table fails a validation check,
                    - A Computation fails.
            2.  Otherwise, send the solutions in the success result.
        Args:
             request: TraversalTopologyRequest
        Returns:
            ComputationResult[List[VectorSet]]
        Raises:
            RookBasisGeneratorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=SequenceTreePermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                TreeException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreeException.MSG,
                    err_code=TreeException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = decision.transaction_request
        
        # Handle the case that the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=TreeException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreeException.MSG,
                    err_code=TreeException.ERR_CODE,
                    ex=SequenceTreeRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SequenceTreeRequestNullException.MSG,
                        err_code=SequenceTreeRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- Extract the transaction participants. ---#
        root = request.origin
        sequence_requests = request.sequence_requests
        branches: List[VectorNodeChain] = []
        
        # --- Perform transaction and state management work. ---#
        for request in sequence_requests:
            computation = self._sequencer.execute(request=request)
            if computation.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    TreeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TreeException.MSG,
                        err_code=TreeException.ERR_CODE,
                        ex=computation.exception,
                    ),
                )
            chain = cast(VectorNodeChain, computation.payload)
            branches.append(chain)
            
        # --- Send the work product. ---#
        tree = VectorNodeTree(root=root, branches=branches)
        return ComputationResult.success(tree)