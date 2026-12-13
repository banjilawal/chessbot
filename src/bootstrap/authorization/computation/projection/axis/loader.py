# src/bootstrap/authorization/projection/axis/loader.py

"""
Module: bootstrap.authorization.projection.axis.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import AxisProjectionDecision
from bootstrap import ProjectionAuthorizationLoader
from domain import Vector, VectorNode
from err import (
    AxisProjectionAuthorizationLoaderException, AxisProjectionPermissionRequestNullException,
    AxisProjectionRequestNullException, EmptyVectorNodeException
)
from microservice import VectorValidationService
from request import (
    AxisProjectionPermissionRequest, AxisProjectionRequest, VectorNodeValidationRequest
)
from transit import VectorNodeCarrier
from util import IdFactory, LoggingLevelRouter


class AxisProjectionAuthorizationLoader(
    ProjectionAuthorizationLoader[
        AxisProjectionPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        vector_validator: VectorValidationService
        
    Provides:
        -   def execute(candidate: Any) -> AxisProjectionDecision

    Super Class:
        ProjectionAuthorizationLoader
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

    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AxisProjectionDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   Validating either
                            -   axis_projection_request.node
                            -   axis_projection_request.x_step
                            -   axis_prjection_request.slope
                        fails.
                    -   The node is empty.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           AxisProjectionDecision
        Raises:
            AxisProjectionAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=AxisProjectionPermissionRequest,
            null_exception=AxisProjectionPermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return AxisProjectionDecision.denial(
                exception=AxisProjectionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionAuthorizationLoaderException.MSG,
                    err_code=AxisProjectionAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(AxisProjectionPermissionRequest, priming.payload)

        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=AxisProjectionRequest,
            null_exception=AxisProjectionRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return AxisProjectionDecision.denial(
                exception=AxisProjectionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionAuthorizationLoaderException.MSG,
                    err_code=AxisProjectionAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(AxisProjectionRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return AxisProjectionDecision.denial(
                    exception=AxisProjectionAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AxisProjectionAuthorizationLoaderException.MSG,
                        err_code=AxisProjectionAuthorizationLoaderException.ERR_CODE,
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
        origin_validation = super().node_validator.concrete_extractor.execute(
            candidate=applicant.origin,
        )
        # Handle the case that applicant.origin is unsafe.
        if origin_validation.is_failure:
            # Send an exception chain in the denial.
            return AxisProjectionDecision.denial(
                exception=AxisProjectionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionAuthorizationLoaderException.MSG,
                    err_code=AxisProjectionAuthorizationLoaderException.ERR_CODE,
                    ex=origin_validation.exception,
                )
            )
        # --- PROCESS_THE_DELTA_ATTRIBUTES. ---#
        delta_validation = self._vector_validator.concrete_extractor.execute(
            candidate=applicant.delta,
        )
        # Handle the case that applicant.delta is unsafe.
        if delta_validation.is_failure:
            # Send an exception chain in the denial.
            return AxisProjectionDecision.denial(
                exception=AxisProjectionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionAuthorizationLoaderException.MSG,
                    err_code=AxisProjectionAuthorizationLoaderException.ERR_CODE,
                    ex=delta_validation.exception,
                )
            )

        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        delta = cast(Vector, delta_validation.payload)
        origin = cast(VectorNode, origin_validation.payload)
        
        # Handle the case that the origin does not contain a Vector.
        if origin.is_empty:
            # Send an exception chain in the denial.
            return AxisProjectionDecision.denial(
                exception=AxisProjectionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxisProjectionAuthorizationLoaderException.MSG,
                    err_code=AxisProjectionAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    )
                )
            )
          
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = AxisProjectionRequest(
            origin=origin,
            delta=delta,
            id=id_table["transaction_id"],
        )
        permission_request = AxisProjectionPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return AxisProjectionDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )