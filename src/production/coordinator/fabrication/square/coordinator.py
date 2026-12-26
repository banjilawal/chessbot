# src/production/coordinator/fabrication/square/coordinator.py

"""
Module: production.coordinator.fabrication.square.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from typing import Optional, cast

from artifcat import BuildResult
from bootstrap import SquareBuildLoader
from domain import Square, SquareBlueprint
from production import BuildCoordinator
from request import SquareBuildRequest
from transit import SquareBuildRouter
from util import LoggingLevelRouter


class SquareBuildCoordinator(
    BuildCoordinator[
        Square
    ]
):
    """
    Role
        -   Coordinator

    Responsibilities:
        1.  Coordinates a multistage, production cycle using factories and routers.

    Attributes:
       loader: SquareBuildLoader
       router: SquareBuildRouter

    Provides:
        -   def execute(request: SquareBuildRequest) -> BuildResult

    Super Class:
        BuildCoordinator
    """
    
    def __init__(
            self,
            loader: Optional[SquareBuildLoader] | None = None,,
            router: Optional[SquareBuildRouter] | None = None,
    ):
        """
        Args:
            loader: Optional[SquareBuildLoader]
            router: Optional[SquareBuildRouter]
        """
        super().__init__(
            loader=loader or SquareBuildLoader(),
            router=router or SquareBuildRouter(),
        )
    
    @property
    def loader(self) -> SquareBuildLoader:
        return cast(SquareBuildLoader, super().loader)
    
    @property
    def router(self) -> SquareBuildRouter:
        return cast(SquareBuildRouter, super().router)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: SquareBuildRequest) -> BuildResult:
        """
        Assemble a Square from the Blueprint's contents.
        Action:
            1.  Send an exception chain in the BuildResult if either:
                -   the loader does not produce a blueprint.
                -   the router does not return a product from the blueprint.
            2.  Otherwise, send the product in the success result.
        Args:
            request: SquareBuildRequest
        Returns:
            BuildResult[Square]
        Raises:
            SquareBuildCoordinatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(request=request)
        if bootstrap.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                SquareBuildCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareBuildCoordinatorException.MSG,
                    err_code=SquareBuildCoordinatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Cast result payload for the product assembly. ---#
        blueprint = cast(SquareBlueprint, bootstrap.payload)
        result = self.router.execute(blueprint)
        
        # Handle the case where a product is not routed back.
        if result.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                SquareBuildCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareBuildCoordinatorException.MSG,
                    err_code=SquareBuildCoordinatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- SEND_THE_WORK_PRODUCT ---#
        return BuildResult.success(cast(Square, result.payload))