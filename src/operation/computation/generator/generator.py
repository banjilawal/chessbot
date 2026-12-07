# src/request/transaction/computation/topology/traversal/request.py

"""
Module: request.transaction.computation.topology.traversal.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from domain import VectorNode
from request import TreeRequest

T = TypeVar("T", bound="TreeRequest")

class TreeRequestGenerator(ABC, Generic[T]):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest from a set of SequenceRequests in a Space
            from a common VectorNode.

     Attributes:
        root: VectorNode

     Provides:

     Super Class:
     """
    _root: VectorNode
    
    def __init__(self, root: VectorNode):
        """
        Args:
            root: VectorNode
        """
        self._root = root
        
    @property
    def root(self) -> VectorNode:
        return self._root
    
    @property
    @abstractmethod
    def tree_request(self) -> T:
        pass
