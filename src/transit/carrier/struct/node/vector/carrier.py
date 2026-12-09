# src/transit/carrier/struct/node/vector/carrier.py

"""
Module: transit.carrier.struct.node.vector.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import VectorNode, VectorNodeBlueprint
from transit import NodeCarrier


class VectorNodeCarrier(NodeCarrier[VectorNode]):
    """
    Role:
        -   Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated VectorNode its Blueprint.

    Attributes:
        has_model: bool
        has_blueprint: bool
        entity: [VectorNode | VectorNodeBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[VectorNodeBlueprint]

    Super Class:
        NodeCarrier
    """
    _model: Optional[VectorNode]
    _blueprint: Optional[VectorNodeBlueprint]
    
    def __init__(
            self,
            model: Optional[VectorNode] | None = None,
            blueprint: Optional[VectorNodeBlueprint] | None = None,
    ):
        """
        Args:
            model: Optional[VectorNode]
            blueprint: Optional[VectorNodeBlueprint]
        """
        super().__init__()
        self._model = model
        self._blueprint = blueprint
    
    @property
    def entity(self) -> Optional[VectorNode | VectorNodeBlueprint]:
        if self.has_concrete_item:
            return self._model
        if self.has_blueprint:
            return self._blueprint
        return None
    
    @property
    def has_concrete_item(self) -> bool:
        return (
                self._blueprint is None and
                self._model is not None and
                isinstance(self._model, VectorNode)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                not self.has_concrete_item and
                self._blueprint is not None and
                isinstance(self._blueprint, VectorNodeBlueprint)
        )
    
    @property
    def is_empty(self) -> bool:
        return self.size == 0
    
    @property
    def is_over_capacity(self) -> bool:
        return self.size > 1
    
    @property
    def is_consistent(self) -> bool:
        return self.size == 1 and self.has_concrete_item or self.has_blueprint
    
    @property
    def size(self) -> int:
        return len([self._model, self._blueprint])
    
    def extract_blueprint(self) -> Optional[VectorNodeBlueprint]:
        if self.is_empty:
            return None
        if self.has_blueprint:
            return self._blueprint
        
        model = cast(VectorNode, self.entity)
        content = model.content
        next_node = model.next
        previous = model.previous
        
        return VectorNodeBlueprint(
            content=content,
            next=next_node,
            previous=previous,
        )
    
    


    