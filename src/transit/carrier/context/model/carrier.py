# src/transit/carrier/context/model/carrier.py

"""
Module: transit.carrier.context.model.carrier
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from abc import ABC
from typing import Generic, TypeVar

from domain import ModelContext
from transit import ContextCarrier

T = TypeVar("T", bound="ModelContext")


class ModelContextCarrier(ContextCarrier[T], ABC, Generic[T]):
    """
    Role:
        - Boundary Carrier Interface

    Responsibilities:
        1.  Transport a hydrated ContextContext or its Blueprint.

    Attributes:
        size: int
        is_empty: bool
        is_not_consistent: bool
        has_model: bool
        has_blueprint: bool
        entity: [Context | ContextBlueprint]


    Provides:
        -   def extract_blueprint() -> Optional[ContextBluerint]

    Super Class:
        ContextCarrier
    """
    
    def __init__(self):
        super().__init__()


    