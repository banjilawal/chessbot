# src/bootstrap/authorization/sequence/axis/loader.py

"""
Module: bootstrap.authorization.sequence.axis.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import SequenceComputationDecision
from bootstrap import ComputationAuthorizationLoader
from domain import VectorNode
from microservice import VectorNodeValidationService
from request import SequencePermissionRequest, SequenceRequest, VectorNodeValidationRequest
from transit import VectorNodeCarrier
from util import LoggingLevelRouter


class SequenceAuthorizationLoader(
    ComputationAuthorizationLoader[SequencePermissionRequest]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        node_validation_service: VectorNodeValidationService
        
    Provides:
        -   def execute(candidate: Any) -> SequenceComputationDecision

    Super Class:
        SequenceAuthorizationLoader
    """

    _node_validation_service: VectorNodeValidationService
    
    def __init__(
            self,
            node_validation_service: Optional[VectorNodeValidationService] | None = None,
    ):
        """
        Args:
            node_validation_service: Optional[VectorNodeValidationService]
        """
        super().__init__()
        self._node_validation_service = node_validation_service or VectorNodeValidationService()
        
    @property
    def node_validation_service(self) -> VectorNodeValidationService:
        return self._node_validation_service
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> SequenceComputationDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   Validating either
                            -   sequence_request.node
                            -   sequence_request.delta
                        fails.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           SequenceDecision
        Raises:
            SequenceAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # Handle the case that priming is not completed.
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=SequencePermissionRequest,
            null_exception=VectorNodeSequencePermissionRequestNullException()
        )
        if priming.is_failure:
            # Send an exception chain in the denial.
            return SequenceComputationDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception,
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(SequencePermissionRequest, priming.payload)
        
        # Handle the case that the permissio_form does not have an id.
        permission_id_validation = self.identity_service.validate_id(
            candidate=permission_form.id
        )
        if permission_id_validation.is_failure:
            # Send an exception chain in the denial.
            return SequenceComputationDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=permission_id_validation.exception,
                )
            )
        # Handle the case that the applicant signature is wrong.
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant.,
            target_model=SequenceRequest,
            null_exception=SequenceRequestNullException()
        )
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return SequenceComputationDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Get the permission_request for type checking the applicant. ---#
        applicant = cast(SequenceRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_APPLICANT_ID_ATTRIBUTE. ---#
        transaction_id_validation = self.identity_service.validate_id(applicant.id)
        # Handle the case that the id is not a number.
        if transaction_id_validation.is_failure:
            # Send an exception chain in the denial.
            return SequenceComputationDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=transaction_id_validation.exception,
                )
            )
        # --- PROCESS_THE_VECTTOR_NODE_CANDIDATE_ATTRIBUTE. ---#
        node_validation = self.node_validation_service.extract_model(
            request=VectorNodeValidationRequest(
                item=VectorNodeCarrier(model=applicant.node),
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the node is flagged.
        if node_validation.is_failure:
            # Send an exception chain in the denial.
            return SequenceComputationDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=node_validation.exception,
                )
            )
        # --- PROCESS_THE_DELTA_CANDIDATE_ATTRIBUTE. ---#
        delta_validation = self.node_validation_service.extract_model(
            request=VectorValidationRequest(
                item=VectorCarrier(model=applicant.delta),
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the delta is flagged.
        if delta_validation.is_failure:
            # Send an exception chain in the denial.
            return SequenceDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=delta_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        node = cast(VectorNode, node_validation.payload)
        delta = cast(Vector, delta_validation.payload)
        transaction_id = cast(int, transaction_id_validation.payload)
        permission_id = cast(int, permission_id_validation.payload)
        
        # --- Prepare a transaction approval. ---#
        approved_applicant = SequenceRequest(
            node=node,
            delta=delta,
            id=transaction_id,
        )
        permission_request = SequencePermissionRequest(
            id=permission_id,
            authorization_applicant=approved_applicant,
        )
        # --- Forward the approval. ---#
        return SequenceDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )