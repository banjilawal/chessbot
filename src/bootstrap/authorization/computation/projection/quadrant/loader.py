# src/bootstrap/authorization/projection/quadrant/loader.py

"""
Module: bootstrap.authorization.projection.quadrant.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, cast

from artifcat import QuadrantProjectionDecision
from bootstrap import ProjectionAuthorizationLoader
from domain import VectorNode
from err import (
    EmptyVectorNodeException, QuadrantProjectionAuthorizationLoaderException,
    QuadrantProjectionPermissionRequestNullException,
    QuadrantProjectionRequestNullException
)
from request import QuadrantProjectionPermissionRequest, QuadrantProjectionRequest
from util import LoggingLevelRouter


class QuadrantProjectionAuthorizationLoader(
    ProjectionAuthorizationLoader[
        QuadrantProjectionPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        
    Provides:
        -   def execute(candidate: Any) -> QuadrantProjectionDecision

    Super Class:
        ProjectionAuthorizationLoader
    """
    
    def __init__(self):
        """"""
        super().__init__()

    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> QuadrantProjectionDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   Validating either
                            -   quadrant_projection_request.node
                            -   quadrant_projection_request.x_step
                            -   quadrant_prjection_request.slope
                        fails.
                    -   The node is empty.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           QuadrantProjectionDecision
        Raises:
            QuadrantProjectionAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=QuadrantProjectionPermissionRequest,
            null_exception=QuadrantProjectionPermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return QuadrantProjectionDecision.denial(
                exception=QuadrantProjectionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectionAuthorizationLoaderException.MSG,
                    err_code=QuadrantProjectionAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(QuadrantProjectionPermissionRequest, priming.payload)

        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=QuadrantProjectionRequest,
            null_exception=QuadrantProjectionRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return QuadrantProjectionDecision.denial(
                exception=QuadrantProjectionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectionAuthorizationLoaderException.MSG,
                    err_code=QuadrantProjectionAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(QuadrantProjectionRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return QuadrantProjectionDecision.denial(
                    exception=QuadrantProjectionAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QuadrantProjectionAuthorizationLoaderException.MSG,
                        err_code=QuadrantProjectionAuthorizationLoaderException.ERR_CODE,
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
            return QuadrantProjectionDecision.denial(
                exception=QuadrantProjectionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectionAuthorizationLoaderException.MSG,
                    err_code=QuadrantProjectionAuthorizationLoaderException.ERR_CODE,
                    ex=origin_validation.exception,
                )
            )
        # --- PROCESS_THE_SLOPE_AND_STEP_ATTRIBUTES. ---#
        lines = []
        for number in [applicant.x_step, applicant.slope]:
            number_validation = self.number_validator.execute(
                candidate=number
            )
            # Handle the case that the number is flagged.
            if number_validation.is_failure:
                # Send an exception chain in the denial.
                return QuadrantProjectionDecision.denial(
                    exception=QuadrantProjectionAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=QuadrantProjectionAuthorizationLoaderException.MSG,
                        err_code=QuadrantProjectionAuthorizationLoaderException.ERR_CODE,
                        ex=number_validation.exception,
                    )
                )
            lines.append(cast(int, number_validation.payload))
        function_table = {
            "slope": lines[0],
            "x_step": lines[1],
        }
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        slope = function_table["slope"]
        x_step = function_table["x_step"]
        origin = cast(VectorNode, origin_validation.payload)
        
        # Handle the case that the origin does not contain a Vector.
        if origin.is_empty:
            # Send an exception chain in the denial.
            return QuadrantProjectionDecision.denial(
                exception=QuadrantProjectionAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantProjectionAuthorizationLoaderException.MSG,
                    err_code=QuadrantProjectionAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    )
                )
            )
          
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = QuadrantProjectionRequest(
            origin=origin,
            slope=slope,
            x_step=x_step,
            id=id_table["transaction_id"],
        )
        permission_request = QuadrantProjectionPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return QuadrantProjectionDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )