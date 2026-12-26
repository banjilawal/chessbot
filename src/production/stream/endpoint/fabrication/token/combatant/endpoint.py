# src/production/stream/endpoint/fabrication/token/combatant/contractor.py

"""
Module: production.stream.endpoint.fabrication.token.combatant.endpoint
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import BuildResult
from domain import CombatantToken, CombatantTokenBlueprint
from err import HomeSquareNullException
from production import TokenBuildEndpoint
from util import IdFactory, LoggingLevelRouter


class CombatantTokenBuildEndpoint(
    TokenBuildEndpoint[
        CombatantToken
    ]
):
    """
    Role
        -   Builder
        
    Responsibilities:
        1.  Instantiate a CombatantToken.

    Attributes:

    Provides:
            -   def execute(blueprint: CombatantTokenBlueprint) -> BuildResult[CombatantToken]

    Super Class:
        ModelBuildContractor
    """
    
    def __init__(self):
        """
        Args:
        """
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: CombatantTokenBlueprint) -> BuildResult[CombatantToken]:
        """
        Routes a CombatantTokenBlueprint subclass to its corresponding SubBuilder.

        Args:
             blueprint: Blueprint[CombatantToken]
        Returns:
            BuildResult[CombatantToken]
        Raises:
            CombatantTokenBuildEndpointException
        """
        method = f"{self.__class__.__name__}"
        
        # Handle the blueprint is null or the wrong type cannot be primed.
        validation = self.priming_validator.execute(
            candidate=blueprint,
            target_model=CombatantTokenBlueprint,
            null_exception=TokenBlueprintNullException(),
        )
        # Send the exception chain on failure.
        if validation.is_failure:
            return BuildResult.failure(
                CombatantTokenBuildEndpointException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=CombatantTokenBuildEndpointException.MSG,
                    err_code=CombatantTokenBuildEndpointException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        fingerprint = cast(CombatantTokenBlueprint, validation.payload)
        # Ensure an id exists.
        id = fingerprint.id or IdFactory.next_id(class_name="CombatantToken")
        
        # Handle the case where the fingerprint does not contain a home_square.
        home_square = fingerprint.home_square
        if home_square is None:
            # Send the exception chain on failure.
            return BuildResult.failure(
                CombatantTokenBuildEndpointException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=CombatantTokenBuildEndpointException.MSG,
                    err_code=CombatantTokenBuildEndpointException.ERR_CODE,
                    ex=HomeSquareNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=HomeSquareNullException.MSG,
                        err_code=HomeSquareNullException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product to the caller. ---#
        model = CombatantToken(
            id=id,
            team=fingerprint.team,
            home_square=home_square,
            footstep=fingerprint.footstep,
            formation=fingerprint.formation,
        )
        return BuildResult.success(model)