# src/production/resource/holder/envelope/envelop.py

"""
Module: production.resource.holder.envelope.envelope
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar

from domain import Model, PrimeExtract
from production import ResourceHolder

T = TypeVar("T", bound="Model")

class Envelope(ResourceHolder, Generic[T]):
    """
    Role
        -   Consumable Data Holder

    Responsibilities:
        1.  Transient object which holds intermediate data refined during a multistage
            validation process.
            
    Attributes:
        prime_extract: PrimeExtract[T]

    Provides:

    Super Class:
    """
    _prime_extract: PrimeExtract[T]
    
    def __init__(self, prime_extract: PrimeExtract[T]):
        """
        Args:
            prime_extract: PrimeExtract[T]
        """
        self._prime_extract = prime_extract
        
    @property
    def prime_extract(self) -> PrimeExtract[T]:
        return self._prime_extract

    