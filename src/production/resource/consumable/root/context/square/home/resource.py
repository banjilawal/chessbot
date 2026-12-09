# src/production/resource/root/context/square/home/resource.py

"""
Module: production.resource.root.context.square.home.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from production import ContextConsumable


class HomeSquareContextConsumable(ContextConsumable[HomeSquareContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for HomeSquareValidator.

    Attributes:
        contextCarrier: HomeSquareContextCarrier
        blueprint: Optional[HomeSquareContextBlueprint]

    Provides:

    Super Class:
        ContextConsumable
    """

    def __init__(
            self,
            reference: HomeSquareContextCarrier,
            blueprint: Optional[HomeSquareContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: HomeSquareContextCarrier
            blueprint: Optional[HomeSquareContextBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> HomeSquareContextCarrier:
        return cast(HomeSquareContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[HomeSquareContextBlueprint]:
        return cast(HomeSquareContextBlueprint, super().blueprint)