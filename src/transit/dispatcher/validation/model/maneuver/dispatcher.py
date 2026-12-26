# src/transit/dispatcher/validator/model/maneuver/dispatcher.py

"""
Module: transit.dispatcher.validator.model.maneuver.dispatcher
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast


from assurance import ManeuverValidator
from artifcat import ValidationResult
from domain import Maneuver
from err import ManeuverValidationDispatcherException
from transit import ValidationDispatcher, ManeuverCarrier
from util import LoggingLevelRouter


class ManeuverValidationDispatcher(ValidationDispatcher[Maneuver]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute Maneuver validation jobs among workers, then forward their results.

    Attributes:
        validator: ManeuverValidator

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[ValidatorCarrier]

    Super Class:
        ValidationDispatcher
    """

    def __init__(
            self,
            validator: Optional[ManeuverValidator] | None = None,
    ):
        """
        Args:
            validator: Optional[ManeuverValidator]
        """
        super().__init__(validator=validator or ManeuverValidator())
        
    @property
    def validator(self) -> ManeuverValidator:
        return cast(ManeuverValidator, super().validator)
    

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[ManeuverCarrier]:
        """
        Send jobs to a ManeuverValidator then forward the results.

        Action:
            1.  Send an exception chain in the ValidationResult if the validator refuses
                certification.
            2.  Otherwise, cast the job payload into a ManeuverCarrier and send in
                the success result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[ManeuverCarrier]
        Raises:
             ManeuverValidationDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff to the validator ---#
        validation = self.validator.execute(candidate)
        
        # Handle the case where the candidate is not safe.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                ManeuverValidationDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ManeuverValidationDispatcherException.MSG,
                    err_code=ManeuverValidationDispatcherException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Forward the work product to the caller. ---#
        carrier = cast(ManeuverCarrier, validation.payload)
        return ValidationResult.success(carrier)