# src/bootstrap/authorization/computation/vector/addition/loader.py

"""
Module: bootstrap.authorization.computation.vector.addition.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, cast

from artifcat import VectorAdditionDecision
from bootstrap import VectorAuthorizationLoader
from domain import Vector
from err import (
    VectorAdditionAuthorizationLoaderException, VectorAdditionPermissionRequestNullException,
    VectorAdditionRequestNullException
)
from request import VectorAdditionPermissionRequest, VectorAdditionRequest
from util import LoggingLevelRouter


class VectorAdditionAuthorizationLoader(
    VectorAuthorizationLoader[
        VectorAdditionPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run validation checks on a vector addution applicant and its fields.
        
    Attributes:

    Provides:
        -   def execute(candidate: Any) -> VectorAdditionDecision

    Super Class:
        VectorAuthorizationLoader
    """
    
    def __init__(self):
        """
        Args:
        """
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorAdditionDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   There is an error with transaction_request.collection
                    -   Validating transaction_request.vector fails.
            2.  Otherwise, send an approval.
        Args:
            candidate: VectorAdditionPermissionRequest
        Returns:
           Decision
        Raises:
            VectorAdditionAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=VectorAdditionPermissionRequest,
            null_exception=VectorAdditionPermissionRequestNullException()
        )
        # Handle the case where priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return VectorAdditionDecision.denial(
                exception=VectorAdditionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorAdditionAuthorizationLoaderException.MSG,
                    err_code=VectorAdditionAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(VectorAdditionPermissionRequest, priming.payload)

        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=VectorAdditionRequest,
            null_exception=VectorAdditionRequestNullException()
        )
        # Handle the case where the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return VectorAdditionDecision.denial(
                exception=VectorAdditionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorAdditionAuthorizationLoaderException.MSG,
                    err_code=VectorAdditionAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(VectorAdditionRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case where either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return VectorAdditionDecision.denial(
                    exception=VectorAdditionAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorAdditionAuthorizationLoaderException.MSG,
                        err_code=VectorAdditionAuthorizationLoaderException.ERR_CODE,
                        ex=id_validation.exception
                    )
                )
            values.append(cast(int, id_validation.payload))
        # --- Log the ids. ---#
        id_table = {
            "permission_id": values[0],
            "transaction_id": values[1],
        }
        
        # --- PROCESS_THE_VECTOR_ATTRIBUTES. ---#
        numbers = []
        for quantity in [applicant.u, applicant.v]:
            # Handle the case where either quantity is unsafe.
            quantity_validation = super().vector_validator.concrete_extractor.execute(
                candidate=quantity
            )
            if quantity_validation.is_failure:
                # Send the exception chain in the denial.
                return VectorAdditionDecision.denial(
                    exception=VectorAdditionAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorAdditionAuthorizationLoaderException.MSG,
                        err_code=VectorAdditionAuthorizationLoaderException.ERR_CODE,
                        ex=quantity_validation.exception
                    )
                )
            numbers.append(cast(Vector, quantity_validation.payload))
        # --- Log the ids. ---#
        vector_table = {
            "u": numbers[0],
            "v": numbers[1],
        }
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        u = vector_table["u"]
        v = vector_table["v"]
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = VectorAdditionRequest(
            u=u,
            v=v,
            id=id_table["applicant_id"],
        )
        permission_request = VectorAdditionPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return VectorAdditionDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )