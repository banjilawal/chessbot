# src/transit/carrier/struct/chart/carrier.py

"""
Module: transit.carrier.struct.chart.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from abc import ABC, abstractmethod
from typing import Generic, Optional, TypeVar, cast

from domain import Chart, ChartBlueprint
from transit import StructCarrier

T = TypeVar("T", bound="Chart")


class ChartCarrier(StructCarrier[T], ABC, Generic[T]):
    """
    Role:
        -   Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated Chart its Blueprint.

    Attributes:
        model: Optional[T]
        blueprint: Optional[ChartBlueprint[T]]
        entity: [T | ChartBlueprint[T]]

    Provides:
        -   def extract_blueprint() -> Optional[ChartBlueprint[T]]

    Super Class:
        StructCarrier
    """
    
    def __init__(
            self,
            model: Optional[T] | None = None,
            blueprint: Optional[ChartBlueprint[T]] | None = None,
    ):
        """
        Args:
            model: Optional[T]
            blueprint: Optional[ChartBlueprint[T]]
        """
        super().__init__(model=model, blueprint=blueprint)
    
    @property
    @abstractmethod
    def entity(self) -> Optional[T | ChartBlueprint[T]]:
        entity = super().entity
        if entity is None:
            return None
        if self.has_concrete_item:
            return cast(T, entity)
        return cast(ChartBlueprint[T], super().entity)
    
    @abstractmethod
    def extract_blueprint(self) -> Optional[ChartBlueprint[T]]:
        pass


    