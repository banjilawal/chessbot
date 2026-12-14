# src/collection/traversable/tree/vector/tree.py

"""
Module: collection.traversable.tree.vector.tree
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import List, Optional, cast

from collection import NodeTree, VectorNodeChain
from domain import Vector, VectorNode



class VectorNodeTree(NodeTree[VectorNode]):
    """
    Role:
        - Data Holder
        - Data protection

    Responsibilities:
        1.  Immutable unordered set of vectors.

    Attributes:
        root: VectorNode
        branches: Optional[List[VectorNodeChain]]

    Provides:

    Super Class:
        Tree
    """
    
    def __init__(self, root: VectorNode, branches: Optional[List[VectorNodeChain]] | None = None):
        """
        Args:
            root: VectorNode
            branches: Optional[List[VectorNodeChain]]
        """
        super().__init__(root=root, branches=branches or [])
        
    @property
    def root(self) -> VectorNode:
        return cast(VectorNode, super().root)
    
    @property
    def branches(self) -> List[VectorNodeChain]:
        return cast(List[VectorNodeChain], super().branches)
        
        
    
        