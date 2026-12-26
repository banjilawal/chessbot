# src/transit/dispatcher/validator/struct/node/squareNode/dispatcher.py

"""
Module: transit.dispatcher.validator.node.squareNode.dispatcher
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from assurance import SquareNodeValidator
from domain import SquareNode
from err import SquareNodeValidationDispatcherException
from transit import ValidationDispatcher, SquareNodeCarrier
from util import LoggingLevelRouter


class SquareNodeValidationDispatcher(ValidationDispatcher[SquareNode]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute SquareNode validation jobs among workers, then forward
            their results.

    Attributes:
        validator: SquareNodeValidator

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[ValidatorCarrier]

    Super Class:
        ValidationDispatcher
    """
    
    def __init__(
            self,
            validator: Optional[SquareNodeValidator] | None = None,
    ):
        """
        Args:
            validator: Optional[SquareNodeValidator]
        """
        super().__init__(validator=validator or SquareNodeValidator())
    
    @property
    def validator(self) -> SquareNodeValidator:
        return cast(SquareNodeValidator, super().validator)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[SquareNodeCarrier]:
        """
        Send jobs to a SquareNodeValidator then forward the results.

        Action:
            1.  Send an exception chain in the ValidationResult if the validator refuses
                certification.
            2.  Otherwise, cast the job payload into a SquareNodeCarrier and send in
                the success result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[SquareNodeCarrier]
        Raises:
             SquareNodeValidationDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff to the validator ---#
        validation = self.validator.execute(candidate)
        
        # Handle the case where the candidate is not safe.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareNodeValidationDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareNodeValidationDispatcherException.MSG,
                    err_code=SquareNodeValidationDispatcherException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Forward the work product to the caller. ---#
        carrier = cast(SquareNodeCarrier, validation.payload)
        return ValidationResult.success(carrier)