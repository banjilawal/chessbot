# src/production/resource/holder/envelope/envelop.py

"""
Module: production.resource.holder.envelope.envelope
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar

from domain import Model
from production import Consumable, ResourceHolder

T = TypeVar("T", bound="Model")

class Envelope(ResourceHolder, Generic[T]):
    """
    Role
        -   Consumable Data Holder

    Responsibilities:
        1.  Transient object which holds intermediate data refined during a multistage
            validation process.
            
    Attributes:
        prime_extract: Consumable[T]

    Provides:

    Super Class:
    """
    _prime_extract: Consumable[T]
    
    def __init__(self, prime_extract: Consumable[T]):
        """
        Args:
            prime_extract: Consumable[T]
        """
        self._prime_extract = prime_extract
        
    @property
    def prime_extract(self) -> Consumable[T]:
        return self._prime_extract

    