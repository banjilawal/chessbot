# src/transit/carrier/struct/node/carrier.py

"""
Module: transit.carrier.struct.node.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import Node
from transit import StructCarrier

T = TypeVar("T", bound="Node")


class NodeCarrier(StructCarrier[T], ABC, Generic[T]):
    """
    Role:
        -   Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated Node its Blueprint.

    Attributes:
        model: Optional[T]
        blueprint: Optional[NodeBlueprint[T]]
        entity: [T | NodeBlueprint[T]]

    Provides:
        -   def extract_blueprint() -> Optional[NodeBlueprint[T]]

    Super Class:
        StructCarrier
    """


    