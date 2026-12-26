# src/bootstrap/authorization/computation/vector/product/loader.py

"""
Module: bootstrap.authorization.computation.vector.product.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ScalarProductDecision
from bootstrap import VectorAuthorizationLoader
from domain import Scalar, Vector
from err import (
    ScalarProductAuthorizationLoaderException, ScalarProductPermissionRequestNullException,
    ScalarProductRequestNullException
)
from microservice import ScalarValidationService
from request import ScalarProductPermissionRequest, ScalarProductRequest
from util import LoggingLevelRouter


class ScalarProductAuthorizationLoader(
    VectorAuthorizationLoader[
        ScalarProductPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run validation checks on a scalar-product applicant and its fields.
        
    Attributes:
        scalar_validator: ScalarValidationService

    Provides:
        -   def execute(candidate: Any) -> ProductDecision

    Super Class:
        VectorAuthorizationLoader
    """
    _scalar_validator: ScalarValidationService
    
    def __init__(
            self,
            scalar_validator: Optional[ScalarValidationService] | None = None,
    ):
        """
        Args:
            scalar_validator: Optional[ScalarValidationService]
        """
        super().__init__()
        self._scalar_validator = scalar_validator or ScalarValidationService()
        
    @property
    def scalar_validator(self) -> ScalarValidationService:
        return self._scalar_validator
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ScalarProductDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   There is an error with transaction_request.collection
                    -   Validating transaction_request.scalar fails.
            2.  Otherwise, send an approval.
        Args:
            candidate: ScalarProductPermissionRequest
        Returns:
           ScalarProductDecision
        Raises:
            ScalarProductAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=ScalarProductPermissionRequest,
            null_exception=ScalarProductPermissionRequestNullException(),
        )
        # Handle the case where priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return ScalarProductDecision.denial(
                exception=ScalarProductAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarProductAuthorizationLoaderException.MSG,
                    err_code=ScalarProductAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception,
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(
            ScalarProductPermissionRequest,
            priming.payload,
        )
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=ScalarProductRequest,
            null_exception=ScalarProductRequestNullException(),
        )
        # Handle the case where the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return ScalarProductDecision.denial(
                exception=ScalarProductAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarProductAuthorizationLoaderException.MSG,
                    err_code=ScalarProductAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(ScalarProductRequest, applicant_signature.payload)

        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case where either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return ScalarProductDecision.denial(
                    exception=ScalarProductAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=ScalarProductAuthorizationLoaderException.MSG,
                        err_code=ScalarProductAuthorizationLoaderException.ERR_CODE,
                        ex=id_validation.exception
                    )
                )
            values.append(cast(int, id_validation.payload))
        # --- Log the ids. ---#
        id_table = {
            "permission_id": values[0],
            "transaction_id": values[1],
        }
        
        # --- PROCESS_THE_VECTOR_ATTRIBUTE. ---#
        vector_validation = super().vector_validator.concrete_extractor.execute(
            candidate=applicant.vector
        )
        # Handle the case where applicant.vector is unsafe.
        if vector_validation.is_failure:
            # Send an exception chain in the denial.
            return ScalarProductDecision.denial(
                exception=ScalarProductAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarProductAuthorizationLoaderException.MSG,
                    err_code=ScalarProductAuthorizationLoaderException.ERR_CODE,
                    ex=vector_validation.exception,
                )
            )
        # --- PROCESS_THE_SCALAR_ATTRIBUTE. ---#
        scalar_validation = self._scalar_validator.concrete_extractor.execute(
            candidate=applicant.scalar
        )
        # Handle the case where applicant.scalar is unsafe.
        if scalar_validation.is_failure:
            # Send an exception chain in the denial.
            return ScalarProductDecision.denial(
                exception=ScalarProductAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarProductAuthorizationLoaderException.MSG,
                    err_code=ScalarProductAuthorizationLoaderException.ERR_CODE,
                    ex=scalar_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        vector = cast(Vector, vector_validation.payload)
        scalar = cast(Scalar, scalar_validation.payload)
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = ScalarProductRequest(
            vector=vector,
            scalar=scalar,
            id=id_table["applicant_id"],
        )
        permission_request = ScalarProductPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return ScalarProductDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )