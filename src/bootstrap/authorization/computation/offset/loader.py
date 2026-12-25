# src/bootstrap/authorization/offset/loader.py

"""
Module: bootstrap.authorization.offset.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import BatchOffsetDecision
from bootstrap import ComputationAuthorizationLoader
from collection import VectorBasis
from domain import Vector
from err import (
    BatchOffsetAuthorizationLoaderException,
    BatchOffsetPermissionRequestNullException, BatchOffsetRequestNullException
)
from microservice import VectorValidationService
from request import BatchOffsetPermissionRequest, BatchOffsetRequest
from util import LoggingLevelRouter


class BatchOffsetAuthorizationLoader(
    ComputationAuthorizationLoader[
        BatchOffsetPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run type and validation checks on a PermissionRequest applicant
            and its fields.
        
    Attributes:
        vector_validator: VectorValidationService
        
    Provides:
        -   def execute(candidate: Any) -> BatchOffsetDecision

    Super Class:
        ComputationAuthorizationLoader
    """
    _vector_validator: VectorValidationService
    
    
    def __init__(
            self,
            vector_validator: Optional[VectorValidationService] | None = None,
    ):
        """
        Args:
            vector_validator: Optional[VectorValidationService]
        """
        super().__init__()
        self._vector_validator = vector_validator or VectorValidationService()
        
    @property
    def vector_validator(self):
        return self._vector_validator

    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BatchOffsetDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   The transaction_request.origin is not a safe vector.
                    -   The transaction_request.basis is null or the wrong type.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           BatchOffsetDecision
        Raises:
            BatchOffsetAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=BatchOffsetPermissionRequest,
            null_exception=BatchOffsetPermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=BatchOffsetAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BatchOffsetAuthorizationLoaderException.MSG,
                    err_code=BatchOffsetAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(BatchOffsetPermissionRequest, priming.payload)

        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=BatchOffsetRequest,
            null_exception=BatchOffsetRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=BatchOffsetAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BatchOffsetAuthorizationLoaderException.MSG,
                    err_code=BatchOffsetAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(BatchOffsetRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return BatchOffsetDecision.denial(
                    exception=BatchOffsetAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BatchOffsetAuthorizationLoaderException.MSG,
                        err_code=BatchOffsetAuthorizationLoaderException.ERR_CODE,
                        ex=id_validation.exception
                    )
                )
            values.append(cast(int, id_validation.payload))
        # --- Log the ids. ---#
        id_table = {
            "permission_id": values[0],
            "transaction_id": values[1],
        }
        
        # --- PROCESS_THE_ORIGIN_ATTRIBUTE. ---#
        origin_validation = self._vector_validator.concrete_extractor.execute(
            candidate=applicant.origin,
        )
        # Handle the case that applicant.origin is unsafe.
        if origin_validation.is_failure:
            # Send an exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=BatchOffsetAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BatchOffsetAuthorizationLoaderException.MSG,
                    err_code=BatchOffsetAuthorizationLoaderException.ERR_CODE,
                    ex=origin_validation.exception,
                )
            )
        # --- PROCESS_BASIS_ATTRIBUTE. ---#
        basis_validation = self.priming_validator.execute(
            candidate=applicant.basis,
            target_model=VectorBasis,
            null_exception=VectorBasisNullException()
        )
        # Handle the case that the basis is broken.
        if basis_validation.is_failure:
            # Send the exception stack in the denial.
            return BatchOffsetDecision.denial(
                exception=BatchOffsetAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BatchOffsetAuthorizationLoaderException.MSG,
                    err_code=BatchOffsetAuthorizationLoaderException.ERR_CODE,
                    ex=basis_validation.exception
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        origin = cast(Vector, origin_validation.payload)
        basis = cast(VectorBasis, basis_validation.payload)

        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = BatchOffsetRequest(
            origin=origin,
            basis=basis,
            id=id_table["transaction_id"],
        )
        permission_request = BatchOffsetPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return BatchOffsetDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )