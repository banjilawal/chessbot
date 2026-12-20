# src/bootstrap/authorization/computation/sequence/axial/horizontal/loader.py

"""
Module: bootstrap.authorization.computation.sequence.axial.horizontal.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import HorizontalSequenceDecision
from assurance import HorizontalAxialValidator
from bootstrap import AxialSequenceAuthorizationLoader
from request import HorizontalSequencePermissionRequest, HorizontalSequenceRequest
from space import HorizontalAxial
from util import LoggingLevelRouter


class HorizontalSequenceAuthorizationLoader(
    AxialSequenceAuthorizationLoader[
        HorizontalSequencePermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        
    Provides:
        -   def execute(candidate: Any) -> HorizontalSequenceDecision

    Super Class:
        AxialSequenceAuthorizationLoader
    """
    
    def __init__(
        self,
        space_validator: Optional[HorizontalAxialValidator] | None = None,
    ):
        """
        Args:
            space_validator: Optional[HorizontalAxialValidator]
        """
        super().__init__(space_validator=space_validator or HorizontalAxialValidator())
        
    @property
    def space_validator(self) -> HorizontalAxialValidator:
        return cast(HorizontalAxialValidator, super().space_validator)

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> HorizontalSequenceDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   Validating either
                            -   diagonal_sequence_request.node
                            -   diagonal_sequence_request.x_step
                            -   diagonal_prjection_request.slope
                        fails.
                    -   The node is empty.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           SequenceDecision
        Raises:
            SequenceAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=HorizontalSequencePermissionRequest,
            null_exception=HorizontalSequencePermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(HorizontalSequencePermissionRequest, priming.payload)
        
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=HorizontalSequenceRequest,
            null_exception=HorizontalSequenceRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(HorizontalSequenceRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return HorizontalSequenceDecision.denial(
                    exception=HorizontalSequenceAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                        err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                        ex=id_validation.exception
                    )
                )
            values.append(cast(int, id_validation.payload))
        # --- Log the ids. ---#
        id_table = {
            "permission_id": values[0],
            "transaction_id": values[1],
        }
        
        # --- PROCESS_SPACE_ATTRIBUTE. ---#
        space_validation = self.space_validator.execute(candidate)
        # Handle the case that priming is not completed.
        if space_validation.is_failure:
            # Send the exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=space_validation.exception
                )
            )

        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        space = cast(HorizontalAxial, space_validation.payload)
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = HorizontalSequenceRequest(
            space=space,
            id=id_table["transaction_id"],
        )
        permission_request = HorizontalSequencePermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return HorizontalSequenceDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )