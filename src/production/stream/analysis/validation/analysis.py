# src/production/stream/analysis/validation/envelop.py

"""
Module: production.stream.analysis.validation.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, TypeVar

from domain import Model
from production import ValidationTrace, Analysis

T = TypeVar("T", bound="Model")

class TraceAnalysis(Analysis, Generic[T]):
    """
    Role
        -   Consumable Data Analysis

    Responsibilities:
        1.  Transient object which holds intermediate data refined during a multistage
            validation process.
            
    Attributes:
        prime_extract: Consumable[T]

    Provides:

    Super Class:
    """
    _prime_extract: ValidationTrace[T]
    
    def __init__(self, prime_extract: ValidationTrace[T]):
        """
        Args:
            prime_extract: Consumable[T]
        """
        self._prime_extract = prime_extract
        
    @property
    def prime_extract(self) -> ValidationTrace[T]:
        return self._prime_extract

    