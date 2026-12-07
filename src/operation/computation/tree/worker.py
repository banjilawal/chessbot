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
from fabrication import VectorBuilder
from operation import Sequencer
from request import TreeRequest
from util import LoggingLevelRouter


class TreeComputer:
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a ComputationRequest

    Attributes:
        vector_builder: VectorBuilder
        permitter: ComputationPermissionDispatcher
        
    Provides:
        -   def execute(request: T) -> ComputationResult

    Super Class:
        Worker
    """
    _sequencer: Sequencer
    
    def __init__(
            self,
            sequencer: Optional[Sequencer] | None = None,
    ):
        """
        Args:
            sequencer: Optional[Sequencer]
        """
        self._sequencer = sequencer or Sequencer()
        
    @property
    def sequencer(self) -> Sequencer:
        return self._sequencer
    
    @LoggingLevelRouter.monitor
    def execute(self, request: TreeRequest) -> ComputationResult:
        """
        Generate the set of vectors in a Rook's traversal basis.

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
            RookBasisGeneratorException
        """
        method = f"{self.__class__.__name__}.execute"
    
        
        # --- Extract the transaction participants. ---#
        root = request.root
        sequence_requests = request.sequence_request_set
        branches: List[VectorNodeChain] = []
        
        # --- Perform transaction and state management work. ---#
        for job in sequence_requests:
            work = self._sequencer.execute(request=job)
            if work.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    TreeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TreeException.MSG,
                        err_code=TreeException.ERR_CODE,
                        mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                        ex=work.exception,
                    ),
                )
            chain = cast(VectorNodeChain, work.payload)
            branches.append(chain)
        # --- Iteration completed. ---#
        tree = VectorNodeTree(root=root, branches=branches)
        # --- Send the work product. ---#
        return ComputationResult.success(tree)