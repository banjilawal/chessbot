# src/assurance/validator/space/axial/vertical/validator.py

"""
Module: assurance.validator.space.axial.vertical.validator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, cast

from artifcat import ValidationResult
from assurance import AxialSpaceValidator
from domain import Vector
from space import VerticalAxis
from util import LoggingLevelRouter



class VerticalAxisValidator(
    AxialSpaceValidator[
        VerticalAxis
    ]
):
    """
    Role
        -   Process Bootstrapper

    Responsibilities:
        1.  Run type safety checks on a Candidate for:
            -   SpaceValidatorRequest[T]
            -   SpaceCarrier[T]
            -   SpaceBlueprint[T]

    Attributes:

    Provides:
        -   def execute(item: Any) -> ValidationResult[VerticalAxis]

    Super Class:
        AxialSpaceValidator
    """
    
    
    def __init__(self):
        """"""
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, bootstrap: Any) -> ValidationResult[VerticalAxis]:
        """
        Extract a safe SpaceBlueprint from the candidate.
        Args:
            bootstrap: Any
        Returns:
            ValidationResult[VerticalAxis]
        Raises:
            VerticalAxisValidatorException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = super().priming_validator.execute(
            candidate=bootstrap,
            target_model=VerticalAxis,
            null_exception=VerticalAxisNullException()
        )
        # Handle the case where priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return ValidationResult.failure(
                exception=VerticalAxisValidatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VerticalAxisValidatorException.MSG,
                    err_code=VerticalAxisValidatorException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        space = cast(VerticalAxis, priming.payload)
        
        # --- PROCESS_ORIGIN_ATTRIBUTE. ---#
        origin_validator = super().vector_validator.concrete_extractor.execute(
            candidate=space.origin
        )
        # Handle the case where priming is not completed.
        if origin_validator.is_failure:
            # Send the exception chain in the denial.
            return ValidationResult.failure(
                exception=VerticalAxisValidatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VerticalAxisValidatorException.MSG,
                    err_code=VerticalAxisValidatorException.ERR_CODE,
                    ex=origin_validator.exception
                )
            )

        # --- EXTRACT_THE_VALIDATOR_PAYLOADS. ---#
        origin = cast(Vector, origin_validator.payload)

        
        # --- FORWARD_THE_APPROVAL. ---#
        return ValidationResult.success(
            VerticalAxis(origin=origin)
        )