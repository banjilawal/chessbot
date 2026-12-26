# src/production/coordinator/fabrication/token/coordinator.py

"""
Module: production.coordinator.fabrication.token.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from typing import Optional, cast

from artifcat import BuildResult
from bootstrap import TokenBuildLoader
from domain import Token, TokenBlueprint
from production import BuildCoordinator
from request import TokenBuildRequest
from transit import TokenBuildRouter
from util import LoggingLevelRouter


class TokenBuildCoordinator(
    BuildCoordinator[
        Token
    ]
):
    """
    Role
        -   Coordinator

    Responsibilities:
        1.  Coordinates a multistage, production cycle using factories and routers.

    Attributes:
       loader: TokenBuildLoader
       router: TokenBuildRouter

    Provides:
        -   def execute(request: TokenBuildRequest) -> BuildResult

    Super Class:
        BuildCoordinator
    """
    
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
        return cast(TokenBuildLoader, super().loader)
    
    @property
    def router(self) -> TokenBuildRouter:
        return cast(TokenBuildRouter, super().router)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: TokenBuildRequest) -> BuildResult:
        """
        Assemble a Token from the Blueprint's contents.
        Action:
            1.  Send an exception chain in the BuildResult if either:
                -   the loader does not produce a blueprint.
                -   the router does not return a product from the blueprint.
            2.  Otherwise, send the product in the success result.
        Args:
            request: TokenBuildRequest
        Returns:
            BuildResult[Token]
        Raises:
            TokenBuildCoordinatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(request=request)
        if bootstrap.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                TokenBuildCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TokenBuildCoordinatorException.MSG,
                    err_code=TokenBuildCoordinatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Cast result payload for the product assembly. ---#
        blueprint = cast(TokenBlueprint, bootstrap.payload)
        result = self.router.execute(blueprint)
        
        # Handle the case where a product is not routed back.
        if result.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                TokenBuildCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TokenBuildCoordinatorException.MSG,
                    err_code=TokenBuildCoordinatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- SEND_THE_WORK_PRODUCT ---#
        return BuildResult.success(cast(Token, result.payload))