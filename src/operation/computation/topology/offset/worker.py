# src/operation/computation/topology/offset/worker.py

"""
Module: operation.computation.topology.offset.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Generic, List, Optional, TypeVar, cast

from artifcat import ComputationResult
from collection import VectorNodeChain, VectorBasis, VectorNodeTree
from domain import Vector, VectorBlueprint, VectorNode
from fabrication import VectorBuilder
from operation import TopologyComputer
from request import ComputationRequest, OffsetTopologyRequest, VectorBuildRequest
from transit import ComputationPermissionDispatcher, VectorCarrier
from util import IdFactory, LoggingLevelRouter

T = TypeVar("T", bound="OffsetTopologyRequest")


class OffsetTopology(TopologyComputer[T], Generic[T]):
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
        TopologyComputer
    """
    _vector_builder: VectorBuilder
    
    def __init__(
            self, permitter: ComputationPermissionDispatcher,
            vector_builder: Optional[VectorBuilder] | None = None,
    ):
        """
        Args:
            permitter: ComputationPermissionDispatcher
        """
        super().__init__(permitter=permitter)
        self._vector_builder = vector_builder or VectorBuilder()
        
    @property
    def vector_builder(self) -> VectorBuilder:
        return self._vector_builder
    
    @property
    def permitter(self) -> ComputationPermissionDispatcher:
        return cast(ComputationPermissionDispatcher, super().permitter)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: OffsetTopologyRequest) -> ComputationResult[VectorNodeTree]:
        """
        Generate the set of vectors in a Bishop's traversal basis.

        Action:
            1.  Send an exception chain in the ComputationResult if either.
                    - The recurrence_table fails a validation check,
                    - A computation fails.
            2.  Otherwise, send the solutions in the success result.
        Args:
             request: OffsetTopologyRequest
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
        origin = request.root
        offsets = request.offsets
        root = origin.content
        if root is None:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                TopologyGeneratorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TopologyGeneratorException.MSG,
                    err_code=TopologyGeneratorException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=VectorNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNullException.MSG,
                        err_code=VectorNullException.ERR_CODE,
                        mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ),
                ),
            )
        solutions = []
        branches: List[VectorNodeChain] = []
        for offset in offsets.iterator:
            x = root.x + offset.x
            y = root.y + offset.y
            
            build = self.vector_builder.execute(
                request=VectorBuildRequest(
                    item=VectorCarrier(blueprint=VectorBlueprint(x=x, y=y)),
                    id=IdFactory.next_id(class_name="Request")
                )
            )
            # Handle the case that a solution is not computed.
            if build.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    TopologyGeneratorException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TopologyGeneratorException.MSG,
                        err_code=TopologyGeneratorException.ERR_CODE,
                        mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                        ex=build.exception,
                    ),
                )
            vector = cast(Vector, build.payload)
            node = VectorNode(content=vector)
            origin.next = node
            chain = VectorNodeChain()
            origin.previous = chain.head
            chain.head.next = origin
            node.next = chain.tail
            chain.tail.previous = node
            origin.next = node
            node.previous = origin
            
            branches.append(chain)
        tree = VectorNodeTree(root=origin, branches=branches)
        # --- Send the work product. ---#
        return ComputationResult.success(tree)