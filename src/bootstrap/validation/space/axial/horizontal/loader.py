# src/bootstrap/validation/space/axial/horizontal/loader.py

"""
Module: bootstrap.validation.space.axial.horizontal.loader
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any

from artifcat import ValidationResult
from bootstrap import AxialSpaceValidationLoader
from space import HorizontalAxis
from util import LoggingLevelRouter



class HorizontalAxisValidationLoader(
    AxialSpaceValidationLoader[
        HorizontalAxis
    ]
):
    """
    Role
        -   Process Bootstrapper

    Responsibilities:
        1.  Run type safety checks on a Candidate for:
            -   SpaceValidationRequest[T]
            -   SpaceCarrier[T]
            -   SpaceBlueprint[T]

    Attributes:

    Provides:
        -   def execute(item: Any) -> ValidationResult[HorizontalAxis]

    Super Class:
        AxialSpaceValidationLoader
    """
    
    
    def __init__(self):
        """"""
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, bootstrap: Any) -> ValidationResult[HorizontalAxis]:
        """
        Extract a safe SpaceBlueprint from the candidate.
        Args:
            bootstrap: Any
        Returns:
            ValidationResult[HorizontalAxis]
        Raises:
            HorizontalAxisValidationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = super().priming_validator.execute(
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
        applicant_signature = super().priming_validator.execute(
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
        
        # --- PROCESS_THE_STEP_FUNCTION_ATTRIBUTE. ---#
        function_validation = super().priming_validator.execute(
            candidate=applicant.spacestep_function,
            target_model=HorizontalAxisStepFunction,
            null_exception=HorizontalSequencePermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if function_validation.is_failure:
            # Send the exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=function_validation.exception
                )
            )
        
        # --- PROCESS_THE_ORIGIN_ATTRIBUTE. ---#
        origin_validation = self._vector_node_validator.concrete_extractor.execute(
            candidate=applicant.origin,
        )
        # Handle the case that applicant.origin is unsafe.
        if origin_validation.is_failure:
            # Send an exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=origin_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        origin = cast(VectorNode, origin_validation.payload)
        step_function = cast(HorizontalAxisStepFunction, function_validation.payload)
        
        # Handle the case that the origin does not contain a Vector.
        if origin.is_empty:
            # Send an exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    )
                )
            )
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = HorizontalSequenceRequest(
            origin=origin,
            step_function=step_function,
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