# src/production/producer/validation/context/producer.py

"""
Module: production.producer.validation.context.producer
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import ValidationResult
from bootstrap import ContextValidationLoader
from domain import Context
from transit import ContextCarrier, ContextValidationRouter
from util import LoggingLevelRouter

T = TypeVar("T", bound="Context")

class ContextValidationProducer(ValidationProducer[T], ABC, Generic[T]):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure an ContextCarrier[T] and its payload are
            safe to use.

    Attributes:
        loader: ContextValidationLoader[T]
        router: ContextValidationRouter[T]

    Provides:
        -   def execute(item: Any) -> ValidationResult[ContextCarrier[T]]:

    Super Class:
        ValidationProducer
    """
    
    def __init__(
            self,
            loader: ContextValidationLoader[T],
            router: ContextValidationRouter[T],
    ):
        """
        Args:
            loader: ContextValidationLoader[T]
            router: ContextValidationRouter[T]
        """
        super().__init__(loader=loader, router=router)
    
    @property
    def loader(self) -> AccountContextValidationLoader:
        return cast(AccountContextValidationLoader, super().loader)
    
    @property
    def router(self) -> AccountContextValidationRouter:
        return cast(AccountContextValidationRouter, super().router)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[ContextCarrier[T]]:
        """
        Assure a candidate is a safe ContextCarrier.

        Args:
            candidate: Any
        Returns:
            ValidationResult[ContextCarrier[T]]
        Raises:
            ContextValidatorException
        """
        pass




    