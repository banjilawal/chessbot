# src/production/coordinator/fabrication/encounter/coordinator.py

"""
Module: production.coordinator.fabrication.encounter.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from typing import Optional, cast

from artifcat import BuildResult
from bootstrap import EncounterBuildLoader
from domain import Encounter, EncounterBlueprint
from production import BuildCoordinator
from request import EncounterBuildRequest
from transit import EncounterBuildRouter
from util import LoggingLevelRouter


class EncounterBuildCoordinator(
    BuildCoordinator[
        Encounter
    ]
):
    """
    Role
        -   Coordinator

    Responsibilities:
        1.  Coordinates a multistage, production cycle using factories and routers.

    Attributes:
       loader: EncounterBuildLoader
       router: EncounterBuildRouter

    Provides:
        -   def execute(request: EncounterBuildRequest) -> BuildResult

    Super Class:
        BuildCoordinator
    """
    
    def __init__(
            self,
            loader: Optional[EncounterBuildLoader] | None = None,,
            router: Optional[EncounterBuildRouter] | None = None,
    ):
        """
        Args:
            loader: Optional[EncounterBuildLoader]
            router: Optional[EncounterBuildRouter]
        """
        super().__init__(
            loader=loader or EncounterBuildLoader(),
            router=router or EncounterBuildRouter(),
        )
    
    @property
    def loader(self) -> EncounterBuildLoader:
        return cast(EncounterBuildLoader, super().loader)
    
    @property
    def router(self) -> EncounterBuildRouter:
        return cast(EncounterBuildRouter, super().router)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: EncounterBuildRequest) -> BuildResult[Encounter]:
        """
        Assemble a Encounter from the Blueprint's contents.
        Action:
            1.  Send an exception chain in the BuildResult if either:
                -   the loader does not produce a blueprint.
                -   the router does not return a product from the blueprint.
            2.  Otherwise, send the product in the success result.
        Args:
            request: EncounterBuildRequest
        Returns:
            BuildResult[Encounter]
        Raises:
            EncounterBuildCoordinatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(request=request)
        if bootstrap.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                EncounterBuildCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterBuildCoordinatorException.MSG,
                    err_code=EncounterBuildCoordinatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Cast result payload for the product assembly. ---#
        blueprint = cast(EncounterBlueprint, bootstrap.payload)
        result = self.router.execute(blueprint)
        
        # Handle the case where a product is not routed back.
        if result.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                EncounterBuildCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterBuildCoordinatorException.MSG,
                    err_code=EncounterBuildCoordinatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- SEND_THE_WORK_PRODUCT ---#
        return BuildResult.success(cast(Encounter, result.payload))