# src/transit/dispatcher/validator/struct/node/coordNode/dispatcher.py

"""
Module: transit.dispatcher.validator.node.coordNode.dispatcher
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from assurance import CoordNodeValidator
from domain import CoordNode
from err import CoordNodeValidationDispatcherException
from transit import ValidationDispatcher, CoordNodeCarrier
from util import LoggingLevelRouter


class CoordNodeValidationDispatcher(ValidationDispatcher[CoordNode]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute CoordNode validation jobs among workers, then forward
            their results.

    Attributes:
        validator: CoordNodeValidator

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[ValidatorCarrier]

    Super Class:
        ValidationDispatcher
    """
    
    def __init__(
            self,
            validator: Optional[CoordNodeValidator] | None = None,
    ):
        """
        Args:
            validator: Optional[CoordNodeValidator]
        """
        super().__init__(validator=validator or CoordNodeValidator())
    
    @property
    def validator(self) -> CoordNodeValidator:
        return cast(CoordNodeValidator, super().validator)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[CoordNodeCarrier]:
        """
        Send jobs to a CoordNodeValidator then forward the results.

        Action:
            1.  Send an exception chain in the ValidationResult if the validator refuses
                certification.
            2.  Otherwise, cast the job payload into a CoordNodeCarrier and send in
                the success result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[CoordNodeCarrier]
        Raises:
             CoordNodeValidationDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff to the validator ---#
        validation = self.validator.execute(candidate)
        
        # Handle the case where the candidate is not safe.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                CoordNodeValidationDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=CoordNodeValidationDispatcherException.MSG,
                    err_code=CoordNodeValidationDispatcherException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Forward the work product to the caller. ---#
        carrier = cast(CoordNodeCarrier, validation.payload)
        return ValidationResult.success(carrier)