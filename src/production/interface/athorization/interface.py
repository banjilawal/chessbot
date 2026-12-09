# src/production/interface/authorization/interface.py

"""
Module: production.interface.authorization.interface
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from artifcat import Decision
from production import ProductionFactory

T = TypeVar("T", bound="Decision")

class AuthorizationFactory(ProductionFactory[Decision], ABC, Generic[T]):
    """
    Role
        - Integrity, Consistency Maintenance

    Responsibilities:
        1.  Run integrity checks on an object or its blueprint encapsulated inside their
            EntityCarrier.
        2.  Makes sure objects or their blueprints are safe before they are used.
        3.  Pluggable authorization module.

    Attributes:
        manager: CollisionManager[T]

    Provides:
        -   def execute(candidate: Any) -> Decision[Blueprint[T]|T]:
    Factory
    """
    pass

    
    def __init__(
            self,
            manager: CollisionManager[T],
            loader: AuthorizationLoader[T],
    ):
        """
        Args:
            manager: CollisionManager[T]
            loader: AuthorizationLoader[T]
        """
        self._manager = manager
        self._loader = loader
        
    @property
    def loader(self) -> AuthorizationLoader:
        return self._loader
     
    @property
    def manager(self) -> CollisionManager[T]:
        return self._manager
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, item: Any) -> Decision:
        """
        Verify the candidate is an EntityCarrier whose payload is safe.
        Args:
            item: Any
        Returns:
           Decision[T]
        Raises:
            ValidatorException
        """
        pass
    
    
