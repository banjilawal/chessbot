# src/production/coordinator/fabrication/token/coordinator.py

"""
Module: production.coordinator.fabrication.token.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Optional, TypeVar

from artifcat import BuildResult
from bootstrap import TokenBuildLoader
from domain import Token
from production import BuildCoordinator
from request import TokenBuildRequest
from transit import TokenBuildRouter
from util import LoggingLevelRouter

T = TypeVar("T", bound="Token")


class TokenBuildCoordinator(BuildCoordinator[T], ABC, Generic[T]):
    """
    Role
        - Builder

    Responsibilities:
        1.  Create an object from the safe blueprint.

    Attributes:
       loader: TokenBuildLoader
       router: TokenBuildRouter

    Provides:
        -   def execute(request: TokenBuildRequest) -> BuildResult

    Super Class:
        BuildCoordinator
    """
    _loader: TokenBuildLoader
    _router: TokenBuildRouter
    
    def __init__(
            self,
            loader: Optional[TokenBuildLoader] | None = None,,
            router: Optional[TokenBuildRouter] | None = None,
    ):
        """
        Args:
            loader: Optional[TokenBuildLoader]
            router: Optional[TokenBuildRouter]
        """
        super().__init__(
            loader=loader or TokenBuildLoader(),
            router=router or TokenBuildRouter(),
        )
    
    @property
    def loader(self) -> TokenBuildLoader:
        return super().loader
    
    @property
    def router(self) -> TokenBuildRouter:
        return super().router
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: TokenBuildRequest) ->BuildResult:
        """
        Assemble an Object from the Blueprint's contents.

        Args:
            request: TokenBuildRequest
        Returns:
           BuildResult
        Raises:
            TokenBuildCoordinatorException
        """
        pass