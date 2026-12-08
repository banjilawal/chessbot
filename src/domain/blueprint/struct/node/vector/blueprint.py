# src/domain/bluprint/struct/node/vector/blueprint.py

"""
Module: domain.bluprint.struct.node.vector.blueprint
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Type, cast

from domain import NodeBlueprint, Vector, VectorNode
from err import VectorNodeNullException


class VectorNodeBlueprint(NodeBlueprint[VectorNode]):
    """
    Role:
        - Structural Wrapper

    Responsibilities:
        1.  Encapsulate a Vector content with pointer references (next/previous) to
            enable doubly-linked traversal.
        2.  Provide type-safe accessors for content inspection and node chaining.

    Attributes:
        content: Optional[Vector]
        next: Optional[VectorNode]
        previous: Optional[VectorNode]
        
    Provides:

    Super class:
        NodeBlueprint
    """
    
    def __init__(
            self,
            content: Optional[Vector] | None = None,
            next: Optional[VectorNode] | None = None,
            previous: Optional[VectorNode] | None = None,
            domain_class: Optional[Type[VectorNode]] | None = None,
            domain_null_exception: Optional[VectorNodeNullException] | None = None,
    ):
        """
        ArgT:
            content: Optional[Vector]
            next: Optional[VectorNode]
            previous: Optional[VectorNode]
            Optional[Type[VectorNode]]
            domain_null_exception: Optional[VectorNodeNullException]
        """
        super().__init__(
            next=next,
            previous=previous,
            domain_class=domain_class or VectorNode,
            domain_null_exception=domain_null_exception or VectorNodeNullException(),
        )
        self._content = content
   
    @property
    def content(self) -> Optional[Vector]:
        return self._content
    
    @property
    def next(self) -> Optional[VectorNode]:
        return super().next
    
    @property
    def previous(self) -> Optional[VectorNode]:
        return super().previous
    
    @property
    def domain_class(self) -> Type[VectorNode]:
        return super().domain_class
    
    @property
    def domain_null_exception(self) -> VectorNodeNullException:
        return cast(VectorNodeNullException, super().domain_null_exception)

    
    