# src/assurance/validator/context/node/vector/validator.py

"""
Module: assurance.validator.context.node.vector.validator
Author: Banji Lawal
Created: 2026-04-03
version: 1.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from assurance import ContextValidator
from domain import VectorNodeContext
from err import VectorNodeContextValidatorException
from production import VectorNodeContextValidationManager
from transit import VectorNodeContextCarrier
from util import LoggingLevelRouter


class VectorNodeContextValidator(
    ContextValidator[VectorNodeContext]
):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure a VectorNodeContextCarrier and its payload are
            safe to use.

    Attributes:
        manager: VectorNodeContextValidationManager

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[VectorNodeContextCarrier]:

    Super Class:
        ContextValidator
    """
    
    def __init__(
            self,
            manager: Optional[VectorNodeContextValidationManager] | None = None,
    ):
        """
        Args:
           manager: Optional[VectorNodeContextValidationManager]
        """
        super().__init__(manager=manager or VectorNodeContextValidationManager())
    
    @property
    def manager(self) -> VectorNodeContextValidationManager:
        return cast(VectorNodeContextValidationManager, super().manager)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[VectorNodeContextCarrier]:
        """
        Assure a candidate is a safe VectorNodeContextCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if the manager does
                not return a validation product.
            2.  Otherwise, send a success result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[VectorNodeContextCarrier]
        Raises:
            VectorNodeContextValidatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Hand the request off to the manager.
        result = self.manager.execute(candidate)
        # Handle the case that the manager does not fulfil the request
        if result.is_failure:
            return ValidationResult.failure(
                VectorNodeContextValidatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeContextValidatorException.MSG,
                    err_code=VectorNodeContextValidatorException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- Forward the work product to the caller. ---#
        carrier = cast(VectorNodeContextCarrier, result.payload)
        return ValidationResult.success(carrier)



    