# src/production/stream/endpoint/fabrication/token/king/contractor.py

"""
Module: production.stream.endpoint.fabrication.token.king.endpoint
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import BuildResult
from domain import KingToken, KingTokenBlueprint
from err import HomeSquareNullException, TokenBlueprintNullException
from production.stream.endpoint.fabrication import TokenBuildEndpoint
from util import IdFactory, LoggingLevelRouter


class KingTokenBuildEndpoint(
    TokenBuildEndpoint[
        KingToken
    ]
):
    """
    Role
        -   Builder
        
    Responsibilities:
        1.  Instantiate a KingToken.

    Attributes:

    Provides:
            -   def execute(blueprint: KingTokenBlueprint) -> BuildResult[KingToken]

    Super Class:
        ModelBuildContractor
    """
    
    def __init__(self):
        """
        Args:
        """
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: KingTokenBlueprint) -> BuildResult[KingToken]:
        """
        Routes a KingTokenBlueprint subclass to its corresponding SubBuilder.

        Args:
             blueprint: Blueprint[KingToken]
        Returns:
            BuildResult[KingToken]
        Raises:
            KingTokenBuildEndpointException
        """
        method = f"{self.__class__.__name__}"
        
        # Handle the blueprint is null or the wrong type cannot be primed.
        validation = self.priming_validator.execute(
            candidate=blueprint,
            target_model=KingTokenBlueprint,
            null_exception=TokenBlueprintNullException(),
        )
        # Send the exception chain on failure.
        if validation.is_failure:
            return BuildResult.failure(
                KingTokenBuildEndpointException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTokenBuildEndpointException.MSG,
                    err_code=KingTokenBuildEndpointException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        fingerprint = cast(KingTokenBlueprint, validation.payload)
        # Ensure an id exists.
        id = fingerprint.id or IdFactory.next_id(class_name="KingToken")
        
        # Handle the case where the fingerprint does not contain a home_square.
        home_square = fingerprint.home_square
        if home_square is None:
            # Send the exception chain on failure.
            return BuildResult.failure(
                KingTokenBuildEndpointException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTokenBuildEndpointException.MSG,
                    err_code=KingTokenBuildEndpointException.ERR_CODE,
                    ex=HomeSquareNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=HomeSquareNullException.MSG,
                        err_code=HomeSquareNullException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product to the caller. ---#
        model = KingToken(
            id=id,
            team=fingerprint.team,
            home_square=home_square,
            alert=fingerprint.alert,
            footstep=fingerprint.footstep,
            formation=fingerprint.formation,
        )
        return BuildResult.success(model)