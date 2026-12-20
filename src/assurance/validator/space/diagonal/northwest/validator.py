# src/assurance/validator/space/diagonal/northwest/validator.py

"""
Module: assurance.validator.space.diagonal.northwest.validator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, cast

from artifcat import ValidationResult
from assurance import DiagonalSpaceValidator
from domain import Vector
from space import NorthwestAxial
from util import LoggingLevelRouter



class NorthwestAxialValidator(
    DiagonalSpaceValidator[
        NorthwestAxial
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
        -   def execute(item: Any) -> ValidationResult[NorthwestAxial]

    Super Class:
        DiagonalSpaceValidator
    """
    
    
    def __init__(self):
        """"""
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, bootstrap: Any) -> ValidationResult[NorthwestAxial]:
        """
        Extract a safe SpaceBlueprint from the candidate.
        Args:
            bootstrap: Any
        Returns:
            ValidationResult[NorthwestAxial]
        Raises:
            NorthwestAxialValidatorException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = super().priming_validator.execute(
            candidate=bootstrap,
            target_model=NorthwestAxial,
            null_exception=NorthwestAxialNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return ValidationResult.failure(
                exception=NorthwestAxialException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestAxialException.MSG,
                    err_code=NorthwestAxialException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        space = cast(NorthwestAxial, priming.payload)
        
        # --- PROCESS_ORIGIN_ATTRIBUTE. ---#
        origin_validator = super().vector_validator.concrete_extractor.execute(
            candidate=space.origin
        )
        # Handle the case that priming is not completed.
        if origin_validator.is_failure:
            # Send the exception chain in the denial.
            return ValidationResult.failure(
                exception=NorthwestAxialException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestAxialException.MSG,
                    err_code=NorthwestAxialException.ERR_CODE,
                    ex=origin_validator.exception
                )
            )

        # --- EXTRACT_THE_VALIDATOR_PAYLOADS. ---#
        origin = cast(Vector, origin_validator.payload)

        
        # --- FORWARD_THE_APPROVAL. ---#
        return ValidationResult.success(
            NorthwestAxial(origin=origin)
        )