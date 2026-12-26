# src/bootstrap/authorization/computation/topology/offset/king/loader.py

"""
Module: bootstrap.authorization.computation.topology.offset.king.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, cast

from artifcat import KingTopologyDecision
from bootstrap import OffsetTopologyAuthorizationLoader
from domain import Vector
from request import KingTopologyPermissionRequest, KingTopologyRequest
from util import LoggingLevelRouter


class KingTopologyAuthorizationLoader(
    OffsetTopologyAuthorizationLoader[
        KingTopologyPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run validation checks on a KingTopology applicant and its fields.
        
    Attributes:
        
    Provides:
        -   def execute(candidate: Any) -> KingTopologyDecision

    Super Class:
        OffsetTopologyAuthorizationLoader
    """
    
    def __init__(self):
        """
        Args:
        """
        super().__init__()

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> KingTopologyDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   Ids are not positive integers.
                    -   The origin is not a safe vector.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           KingTopologyDecision
        Raises:
            KingTopologyAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=KingTopologyPermissionRequest,
            null_exception=KingTopologyPermissionRequestNullException()
        )
        # Handle the case where priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return KingTopologyDecision.denial(
                exception=KingTopologyAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyAuthorizationLoaderException.MSG,
                    err_code=KingTopologyAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(KingTopologyPermissionRequest, priming.payload)
        
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=KingTopologyRequest,
            null_exception=KingTopologyRequestNullException()
        )
        # Handle the case where the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return KingTopologyDecision.denial(
                exception=KingTopologyAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyAuthorizationLoaderException.MSG,
                    err_code=KingTopologyAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(KingTopologyRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case where either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return KingTopologyDecision.denial(
                    exception=KingTopologyAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KingTopologyAuthorizationLoaderException.MSG,
                        err_code=KingTopologyAuthorizationLoaderException.ERR_CODE,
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
        origin_validation = self.vector_validator.concrete_extractor.execute(
            candidate=applicant.origin
        )
        # Handle the case where priming is not completed.
        if origin_validation.is_failure:
            # Send the exception chain in the denial.
            return KingTopologyDecision.denial(
                exception=KingTopologyAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyAuthorizationLoaderException.MSG,
                    err_code=KingTopologyAuthorizationLoaderException.ERR_CODE,
                    ex=origin_validation.exception
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        origin = cast(Vector, origin_validation.payload)
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = KingTopologyRequest(
            origin=origin,
            id=id_table["transaction_id"],
        )
        permission_request = KingTopologyPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return KingTopologyDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )