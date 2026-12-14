# src/production/stream/endpoint/fabrication/account/human/contractor.py

"""
Module: production.stream.endpoint.fabrication.account.human.endpoint
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import BuildResult
from domain import HumanAccount, HumanAccountBlueprint
from err import HumanAccountBuildEndpointException, HumanAccountNullException, AccountBlueprintNullException
from fabrication import AccountBuildEndpoint
from util import IdFactory, LoggingLevelRouter

class HumanAccountBuildEndpoint(AccountBuildEndpoint[HumanAccount]):
    """
    Role
        -   Builder
        
    Responsibilities:
        1.  Instantiate a concrete HumanAccount.

    Attributes:

    Provides:
            -   def execute(blueprint: HumanAccountBlueprint) -> BuildResult[HumanAccount]

    Super Class:
        AccountBuildEndpoint
    """
    
    def __init__(self):
        """
        Args:
        """
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: HumanAccountBlueprint) -> BuildResult[HumanAccount]:
        """
        Routes a HumanAccountBlueprint subclass to its corresponding SubBuilder.

        Args:
             blueprint: Blueprint[HumanAccount]
        Returns:
            BuildResult[HumanAccount]
        Raises:
            HumanAccountBuildEndpointException
        """
        method = f"{self.__class__.__name__}"
        
        # Handle the blueprint is null or the wrong type cannot be primed.
        validation = self.priming_validator.execute(
            candidate=blueprint,
            target_model=HumanAccountBlueprint,
            null_exception=AccountBlueprintNullException(),
        )
        # Send the exception chain on failure.
        if validation.is_failure:
            return BuildResult.failure(
                HumanAccountBuildEndpointException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HumanAccountBuildEndpointException.MSG,
                    err_code=HumanAccountBuildEndpointException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        fingerprint = cast(HumanAccountBlueprint, validation.payload)
        # Ensure an id exists.
        id = fingerprint.id or IdFactory.next_id(class_name="HumanAccount")
        
        # --- Send the work product to the caller. ---#
        model = HumanAccount(
            id=id,
            name=fingerprint.name,
            coord=fingerprint.coord,
            formation=fingerprint.formation,
        )
        model.occupant = fingerprint.occupant
        model.state = fingerprint.validation_state
        return BuildResult.success(model)