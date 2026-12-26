# src/geometry/span/service/operation/edge/exception.py

"""
Module: geometry.span.service.operation.edge.operation
Author: Banji Lawal
Created: 2026-03-11
version: 1.0.0
"""

from __future__ import annotations

from typing import Dict, List

from domain.struct.node import SquareNode
from graph.domain.graph import Graph
from microservice.edge import Edge, EdgeBuilder, PushingEdgeException
from system import BuildResult, InsertionResult, LoggingLevelRouter
from math.span import AsymmetricEdgeBuilderException, NodeEdgeHandlerException, SymmetricEdgeBuilderException

class NodeEdgeHandler:
    
    @classmethod
    @LoggingLevelRouter.monitor
    def build_symmetric_edges(
            cls,
            node_dict: Dict[str, SquareNode],
            edge_builder: EdgeBuilder = EdgeBuilder(),
    ) -> BuildResult[List[Edge]]:
        """
        Action:
            Build a dictionary of adjacent edges from a square hashtable., from a square hashtable.
            
        Args:
            edge_builder: EdgeBuilder
            node_dict: Dict[str, Node]
            
        Returns:
            BuildResult[Dict[str, Edge]]
            
        Raises:
            SymmetricEdgeBuilderException
        """
        method = f"{cls.__class__.__name__}.build"
        
        edges: List[Edge] = []
        for key in node_dict:
            
            tail_node: SquareNode = None
            head_node: SquareNode = node_dict[key]

            if key.upper() == "head".upper:
                tail_node = node_dict["tail"]
            else:
                tal_node = node_dict["head"]
                
            build_result = edge_builder.execute(
                head=head_node,
                tail=tail_node,
            )   
            # Handle the case where the edge is not built
            if build_result.is_failure:
                # Send the exception chain on failure.
                return BuildResult.failure(
                    NodeEdgeHandlerException(
                        cls_mthd=method,
                        cls_name=cls.__class__.__name__,
                        msg=NodeEdgeHandlerException.MSG,
                        err_code=NodeEdgeHandlerException.ERR_CODE,
                        ex=SymmetricEdgeBuilderException(
                            cls_mthd=method,
                            op=SymmetricEdgeBuilderException.OP,
                            msg=SymmetricEdgeBuilderException.MSG,
                            err_code=SymmetricEdgeBuilderException.ERR_CODE,
                            ex=build_result.exception
                        )
                    )
                )
            edges.append(build_result.authorization_applicant)
        return BuildResult.success(edges)
    
    @classmethod
    @LoggingLevelRouter.monitor
    def build__edge(
            cls,
            node_dict: Dict[str, SquareNode],
            edge_builder: EdgeBuilder = EdgeBuilder(),
    ) -> BuildResult[List[Edge]]:
        """
        Action:
            Build a dictionary of adjacent edges from a square hashtable., from a square hashtable.

        Args:
            edge_builder: EdgeBuilder
            node_dict: Dict[str, Square]

        Returns:
            BuildResult[List[Edge]]

        Raises:
            AsymmetricEdgeBuilderException
        """
        method = f"{cls.__class__.__name__}.build"
        
        build_result = edge_builder.execute(
            head=node_dict["head"],
            tail=node_dict["tail"],
        )
        # Handle the case where the edge is not built
        if build_result.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                NodeEdgeHandlerException(
                    cls_mthd=method,
                    cls_name=cls.__class__.__name__,
                    msg=NodeEdgeHandlerException.MSG,
                    err_code=NodeEdgeHandlerException.ERR_CODE,
                    ex=AsymmetricEdgeBuilderException(
                        cls_mthd=method,
                        op=AsymmetricEdgeBuilderException.OP,
                        msg=AsymmetricEdgeBuilderException.MSG,
                        err_code=AsymmetricEdgeBuilderException.ERR_CODE,
                        ex=build_result.exception
                    )
                )
            )
        return BuildResult.success(List[build_result.authorization_applicant])
    
    @classmethod
    @LoggingLevelRouter.monitor
    def insert_edges(
            cls,
            graph: Graph,
            edges: List[Edge],
    ) -> InsertionResult:
        """
        Args:
            graph: Graph
            edge_dict: Dict[str, Edge]
        """
        method = f"{cls.__class__.__name__}.add_edge_pair_to_graph"
        
        for edge in edges:
            push_result = graph.edges.push(item=edge)
            # Handle the case where the edge is not in the graph.
            if push_result.is_failure:
                # Send the exception chain on failure.
                return InsertionResult.failure(
                    NodeEdgeHandlerException(
                        cls_mthd=method,
                        cls_name=cls.__class__.__name__,
                        msg=NodeEdgeHandlerException.MSG,
                        err_code=NodeEdgeHandlerException.ERR_CODE,
                        ex=PushingEdgeException(
                            cls_mthd=method,
                            op=PushingEdgeException.OP,
                            msg=PushingEdgeException.MSG,
                            err_code=PushingEdgeException.ERR_CODE,
                            mthd_rslt_type=PushingEdgeException.MTHD_RSLT,
                            ex=push_result.exception
                        )
                    )
                )
        return InsertionResult.success()
    
        