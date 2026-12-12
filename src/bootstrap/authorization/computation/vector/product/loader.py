# src/bootstrap/authorization/vector/product/loader.py

"""
Module: bootstrap.authorization.vector.product.loader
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
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:

    Provides:
        -   def execute(candidate: Any) -> ProductDecision

    Super Class:
        VectorComputationAuthorizationLoader
    """
    
    _scalar_validation_service: ScalarValidationService
    
    def __init__(
            self,
            scalar_validation_service: Optional[ScalarValidationService] | None = None,
    ):
        """
        Args:
            scalar_validation_service: Optional[ScalarValidationService]
        """
        super().__init__()
        self._scalar_validation_service = scalar_validation_service or ScalarValidationService()
        
    @property
    def scalar_validation_service(self) -> ScalarValidationService:
        return self._scalar_validation_service
    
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
           Decision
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
        # Handle the case that priming is not completed.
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
        # Handle the case that the applicant signature is wrong.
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
            # Handle the case that either id is unsafe.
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
        vector_validation = self._vector_validation_service.concrete_extractor.execute(
            candidate=applicant.vector
        )
        # Handle the case that applicant.vector is unsafe.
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
        scalar_validation = self._scalar_validation_service.concrete_extractor.execute(
            candidate=applicant.scalar
        )
        # Handle the case that applicant.scalar is unsafe.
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