# src/production/coordinator/fabrication/account/coordinator.py

"""
Module: production.coordinator.fabrication.account.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from typing import Optional, cast

from artifcat import BuildResult
from bootstrap import AccountBuildLoader
from domain import Account, AccountBlueprint
from production import BuildCoordinator
from request import AccountBuildRequest
from transit import AccountBuildRouter
from util import LoggingLevelRouter


class AccountBuildCoordinator(
    BuildCoordinator[
        Account
    ]
):
    """
    Role
        -   Coordinator

    Responsibilities:
        1.  Coordinates a multistage, production cycle using factories and routers.

    Attributes:
       loader: AccountBuildLoader
       router: AccountBuildRouter

    Provides:
        -   def execute(request: AccountBuildRequest) -> BuildResult

    Super Class:
        BuildCoordinator
    """
    
    def __init__(
            self,
            loader: Optional[AccountBuildLoader] | None = None,,
            router: Optional[AccountBuildRouter] | None = None,
    ):
        """
        Args:
            loader: Optional[AccountBuildLoader]
            router: Optional[AccountBuildRouter]
        """
        super().__init__(
            loader=loader or AccountBuildLoader(),
            router=router or AccountBuildRouter(),
        )
    
    @property
    def loader(self) -> AccountBuildLoader:
        return cast(AccountBuildLoader, super().loader)
    
    @property
    def router(self) -> AccountBuildRouter:
        return cast(AccountBuildRouter, super().router)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: AccountBuildRequest) -> BuildResult[Account]:
        """
        Assemble a Account from the Blueprint's contents.
        Action:
            1.  Send an exception chain in the BuildResult if either:
                -   the loader does not produce a blueprint.
                -   the router does not return a product from the blueprint.
            2.  Otherwise, send the product in the success result.
        Args:
            request: AccountBuildRequest
        Returns:
            BuildResult[Account]
        Raises:
            AccountBuildCoordinatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(request=request)
        if bootstrap.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                AccountBuildCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountBuildCoordinatorException.MSG,
                    err_code=AccountBuildCoordinatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Cast result payload for the product assembly. ---#
        blueprint = cast(AccountBlueprint, bootstrap.payload)
        result = self.router.execute(blueprint)
        
        # Handle the case where a product is not routed back.
        if result.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                AccountBuildCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountBuildCoordinatorException.MSG,
                    err_code=AccountBuildCoordinatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- SEND_THE_WORK_PRODUCT ---#
        return BuildResult.success(cast(Account, result.payload))