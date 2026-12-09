# src/production/stream/trace/struct/node/resource.py

"""
Module: production.stream.trace.struct.node.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar, cast

from domain import Node, NodeBlueprint
from production import StructValidationTrace
from transit import NodeCarrier

T = TypeVar("T", bound="Node")

class NodeValidationTrace(StructValidationTrace[T], Generic[T]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for NodeValidator.

    Attributes:
        carrier: NodeCarrier[T]
        blueprint: Optional[NodeBlueprint]

    Provides:

    Super Class:
        StructConsumable
    """

    def __init__(
            self,
            reference: NodeCarrier[T],
            blueprint: Optional[NodeBlueprint[T]] | None = None,
    ):
        """
        Args:
            reference: NodeCarrier[T]
            blueprint: Optional[NodeBlueprint[T]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> NodeCarrier[T]:
        return cast(NodeCarrier[T], super().reference)
    
    @property
    def blueprint(self) -> Optional[NodeBlueprint[T]]:
        return cast(NodeBlueprint[T], super().blueprint)