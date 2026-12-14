# src/bootstrap/authorization/computation/vector/distance/loader.py

"""
Module: bootstrap.authorization.computation.vector.distance.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import DistanceDecision
from bootstrap import VectorAuthorizationLoader
from domain import Vector
from err import (
    DistanceAuthorizationLoaderException, DistancePermissionRequestNullException,
    DistanceRequestNullException
)
from microservice import VectorValidationService
from request import DistancePermissionRequest, DistanceRequest
from util import LoggingLevelRouter


class DistanceAuthorizationLoader(
    VectorAuthorizationLoader[
        DistancePermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        validation_service: VectorValidationService

    Provides:
        -   def execute(candidate: Any) -> DistanceDecision

    Super Class:
        DistanceAuthorizationLoader
    """
    _validator: VectorValidationService
    
    def __init__(
            self,
            validation_service: Optional[VectorValidationService] | None = None,
    ):
        """
        Args:
            validation_service: Optional[VectorValidationService]
        """
        super().__init__()
        self._validator = validation_service or VectorValidationService()
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DistanceDecision:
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
            candidate: DistancePermissionRequest
        Returns:
           Decision
        Raises:
            DistanceAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=DistancePermissionRequest,
            null_exception=DistancePermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return DistanceDecision.denial(
                exception=DistanceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DistanceAuthorizationLoaderException.MSG,
                    err_code=DistanceAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(DistancePermissionRequest, priming.payload)

        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant.vector_applicant,
            target_model=DistanceRequest,
            null_exception=DistanceRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return DistanceDecision.denial(
                exception=DistanceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DistanceAuthorizationLoaderException.MSG,
                    err_code=DistanceAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(DistanceRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        items = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return DistanceDecision.denial(
                    exception=DistanceAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=DistanceAuthorizationLoaderException.MSG,
                        err_code=DistanceAuthorizationLoaderException.ERR_CODE,
                        ex=id_validation.exception
                    )
                )
            items.append(cast(int, id_validation.payload))
        # --- Log the ids. ---#
        id_table = {
            "permission_id": items[0],
            "transaction_id": items[1],
        }
        
        # --- PROCESS_THE_VECTOR_ATTRIBUTES. ---#
        values = []
        for quantity in [applicant.u, applicant.v]:
            # Handle the case that either quantity is unsafe.
            quantity_validation = super().vector_validator.concrete_extractor.execute(
                candidate=quantity
            )
            if quantity_validation.is_failure:
                # Send the exception chain in the denial.
                return DistanceDecision.denial(
                    exception=DistanceAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=DistanceAuthorizationLoaderException.MSG,
                        err_code=DistanceAuthorizationLoaderException.ERR_CODE,
                        ex=quantity_validation.exception
                    )
                )
            values.append(cast(Vector, quantity_validation.payload))
        # --- Log the ids. ---#
        vector_table = {
            "u": values[0],
            "v": values[1],
        }
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        u = vector_table["u"]
        v = vector_table["v"]
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = DistanceRequest(
            u=u,
            v=v,
            id=id_table["applicant_id"],
        )
        permission_request = DistancePermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return DistanceDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )