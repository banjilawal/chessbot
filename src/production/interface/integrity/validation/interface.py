# src/production/interface/integrity/validation/interface.py

"""
Module: production.interface.integrity.validation.interface
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from artifcat import ValidationResult
from domain import Model
from production import IntegrityFactory

T = TypeVar("T", bound="Model")

class ValidationFactory(IntegrityFactory[ValidationResult], ABC, Generic[T]):
    """
    Role
        - Integrity, Consistency Maintenance

    Responsibilities:
        1.  Run integrity checks on an object or its blueprint encapsulated inside their
            EntityCarrier.
        2.  Makes sure objects or their blueprints are safe before they are used.
        3.  Pluggable validation module.

    Attributes:
        manager: EnvelopeManager[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[Blueprint[T]|T]:
    Factory
        IntegrityFactory
    """
    pass
    
    
