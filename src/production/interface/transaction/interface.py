# src/production/interface/transaction/interface.py

"""
Module: production.interface.interface/transaction.interface
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from artifcat import TransactionResult
from production import ProductionFactory

T = TypeVar("T", bound="TransactionResult")

class TransactionFactory(ProductionFactory[T], ABC, Generic[T]):
    """
    Role
        - Transaction, Consistency Maintenance

    Responsibilities:
        1.  Run transaction checks on an object or its blueprint encapsulated inside their
            EntityCarrier.
        2.  Makes sure objects or their blueprints are safe before they are used.
        3.  Pluggable validation module.

    Attributes:
        manager: EnvelopeManager[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[Blueprint[T]|T]:
    Super
        Factory
    """
    pass
    
    
