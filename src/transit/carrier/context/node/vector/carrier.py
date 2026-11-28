# src/transit/carrier/context/node/vectorNode/carrier.py

"""
Module: transit.carrier.context.node.vectorNode.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import VectorNodeContext, VectorNodeContextBlueprint
from transit import NodeContextCarrier


class VectorNodeContextCarrier(NodeContextCarrier[VectorNodeContext]):
    """
    Role:
        - Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated VectorNodeContext or its Blueprint.

    Attributes:
        size: int
        is_empty: bool
        is_not_consistent: bool
        has_node: bool
        has_blueprint: bool
        entity: [VectorNodeContext|VectorNodeContextBlueprint]

    Provides:
        -   def extract_blueprint() -> Optional[VectorNodeContextBlueprint]

    Super Class:
        NodeContextCarrier
    """
    
    _model: Optional[VectorNodeContext]
    _blueprint: Optional[VectorNodeContextBlueprint]
    
    def __init__(
            self,
            model: Optional[VectorNodeContext] | None = None,
            blueprint: Optional[VectorNodeContextBlueprint] | None = None,
    ):
        """
        Args:
            model: Optional[VectorNodeContext]
            blueprint: Optional[VectorNodeContextBlueprint]
        """
        super().__init__()
        self._model = model
        self._blueprint = blueprint
    
    @property
    def entity(self) -> Optional[VectorNodeContext |VectorNodeContextBlueprint]:
        if self.is_empty:
            return None
        if self.has_model:
            return self._model
        return self._blueprint
    
    @property
    def has_model(self) -> bool:
        return (
                self._model is not None and
                self._blueprint is None and
                isinstance(self._model, VectorNodeContext)
        )
    
    @property
    def has_blueprint(self) -> bool:
        return (
                self._model is None and
                self._blueprint is not None and
                isinstance(self._blueprint, VectorNodeContextBlueprint)
        )
    
    @property
    def size(self) -> int:
        return len([self._model, self._blueprint])
    
    @property
    def is_empty(self) -> bool:
        return self.size == 0
    
    @property
    def is_not_consistent(self) -> bool:
        return self.size > 1
     
    def extract_blueprint(self) -> Optional[VectorNodeContextBlueprint]:
        if self.is_empty: return None
        if self.has_blueprint: return self._blueprint
        
        model = cast(VectorNodeContext, self._model)
        return VectorNodeContextBlueprint(
            x=model.x,
            y=model.y,
            vector=model.vector,
        )

