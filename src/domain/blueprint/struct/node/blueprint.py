# src/domain/bluprint/struct/node/blueprint.py

"""
Module: domain.bluprint.struct.node.blueprint
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, Type, TypeVar

from domain import Node, StructBlueprint
from err import NodeNullException, VectorNodeNullException

T =TypeVar("T", bound="Node")

class NodeBlueprint(StructBlueprint[T], ABC, Generic[T]):
    """
     Role:
        1.  Metadata

     Responsibilities:
         1.  Provide attributes for hydrating a Node.

     Attributes:
         domain_class: Type[T]
         domain_null_exception: NodeNullException

     Provides:

     Super class:
        StructBlueprint
     """
    _next: Optional[T]
    _previous: Optional[T]
    
    def __init__(
            self,
            domain_class: Type[T],
            next: Optional[T] | None = None,
            previous: Optional[T] | None = None,
            domain_null_exception: Optional[NodeNullException] | None = None,
    ):
        """
        ArgT:
            domain_class: Type[T]
            next: Optional[T]
            previous: Optional[T]
            domain_null_exception: Optional[NodeNullException]
        """
        super().__init__(
            domain_class=domain_class,
            domain_null_exception=domain_null_exception or VectorNodeNullException()
        )
        self._next = next
        self._previous = previous

    @property
    def next(self) -> Optional[T]:
        return self._next
    
    @property
    def previous(self) -> Optional[T]:
        return self._previous


        


    
    
        
