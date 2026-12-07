# src/operation/computation/worker.py

"""
Module: operation.computation.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Optional, TypeVar, cast

from artifcat import ComputationResult
from collection import VectorBasis, VectorNodeTree
from domain import Vector, VectorBlueprint
from fabrication import VectorBuilder
from operation import TopologyComputer, Sequencer
from operation.computation.tree.worker import TreeComputer
from request import TraversalTopologyRequest, VectorBuildRequest
from transit import QueenTopologyPermissionDispatcher, TraversalTopologyPermissionDispatcher, VectorCarrier
from util import IdFactory, LoggingLevelRouter


T = TypeVar("T", bound="TraversalTopologyRequest")


class TraversalTopology(TopologyComputer[T], ABC, Generic[T]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a TraversalTopologyRequest

    Attributes:
        vector_builder: VectorBuilder
        permitter: TraversalTopologyPermissionDispatcher
        
    Provides:
        -   def execute(request: T) -> ComputationResult

    Super Class:
        Worker
    """
    _tree_computer: TreeComputer
    _vector_builder: VectorBuilder
    _sequencer: Sequencer
    
    def __init__(
            self,
            permitter: TraversalTopologyPermissionDispatcher,
            tree_computer: Optional[TreeComputer] | None = None,
            vector_builder: Optional[VectorBuilder] | None = None,
            sequencer: Optional[Sequencer] | None = None,
    ):
        """
        Args:
            permitter: raversalTopologyPermissionDispatcher
            tree_computer: Optional[TreeComputer]
            sequencer: Optional[VectorNodeSequencer]
        """
        super().__init__(permitter=permitter)
        self._tree_computer = tree_computer or TreeComputer()
        self._vector_builder = vector_builder or VectorBuilder()
        self._sequencer = sequencer or Sequencer()
        
    @property
    def tree_computer(self) -> TreeComputer:
        return self._tree_computer
        
    @property
    def sequencer(self) -> Sequencer:
        return self._sequencer
        
    @property
    def vector_builder(self) -> VectorBuilder:
        return self._vector_builder
    
    @property
    def permitter(self) -> TraversalTopologyPermissionDispatcher:
        return cast(TraversalTopologyPermissionDispatcher, super().permitter)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: TraversalTopologyRequest) -> ComputationResult[VectorNodeTree]:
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
        
        # Handle the case that the origin is not safe to use.
        origin_validation = self._math_toolkit.origin.validator.execute(candidate=origin)
        if origin_validation.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                TopologyGeneratorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TopologyGeneratorException.MSG,
                    err_code=TopologyGeneratorException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=origin_validation.exception,
                ),
            )
        # Handle the case that the basis is not valid.
        basis_validation = self._priming_validator.execute(
            request=basis_vectors,
            candidate=Type[VectorBasis],
            null_exception=VectorSetNullException(),
        )
        if basis_validation.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                TopologyGeneratorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TopologyGeneratorException.MSG,
                    err_code=TopologyGeneratorException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=basis_validation.exception,
                ),
            )
        origin = request.origin
        traversals = request.traversals
        root = cast(Vector, origin_validation.payload)
        traversals = cast(VectorBasis, basis_validation.payload)
        
        solutions = []
        
        for traversal in traversals.iterator:
            x = origin.x + traversal.x
            y = origin.y + traversal.y
            
            computation = self.vector_builder.execute(
                request=VectorBuildRequest(
                    item=VectorCarrier(blueprint=VectorBlueprint(x=x, y=y)),
                    id=IdFactory.next_id(class_name="Request")
                )
            )
            # Handle the case that a solution is not computed.
            if computation.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    TopologyGeneratorException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TopologyGeneratorException.MSG,
                        err_code=TopologyGeneratorException.ERR_CODE,
                        mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                        ex=computation.exception,
                    ),
                )
            solutions.append(cast(Vector, computation.payload))
        vector_set = VectorBasis(tuple(solutions))
        tree = VectorNodeTree(root=origin, branches=[vector_set])
        # --- Send the work product. ---#
        return ComputationResult.success(tree)