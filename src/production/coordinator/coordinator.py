# src/production/coordinator/coordinator.py

"""
Module: production.coordinator.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from artifcat import Result
from transit import Router

T = TypeVar("T", bound="Result")

class ProductionCoordinator(ABC, Generic[T]):
    """
    Role
        -   Coordinator

    Responsibilities:
        Coordinates a multistage, production cycle using factories and routers.

    Attributes:

    Provides:

    Super Class:
    """
    pass
    _router: Router[T]
    
    def __init__(self, router: Router[T]):
        self._router = router
        
    @property
    def router(self) -> Router[T]:
        return self._router




    