# src/bootstrap/authorization/computation/topology/traversal/bishop/loader.py

"""
Module: bootstrap.authorization.computation.topology.traversal.bishop.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import BishopTopologyDecision
from bootstrap import TraversalTopologyAuthorizationLoader
from domain import Vector
from request import BishopTopologyPermissionRequest, BishopTopologyRequest
from util import LoggingLevelRouter


class BishopTopologyAuthorizationLoader(
    TraversalTopologyAuthorizationLoader[
        BishopTopologyPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        
    Provides:
        -   def execute(candidate: Any) -> BishopTopologyDecision

    Super Class:
        TraversalTopologyAuthorizationLoader
    """
    
    def __init__(
        self,
        origin_validator: Optional[BishopOffsetValidator] | None = None,
    ):
        """
        Args:
            origin_validator: Optional[BishopOffsetValidator]
        """
        super().__init__(origin_validator=origin_validator or BishopOffsetValidator())
        
    @property
    def origin_validator(self) -> BishopOffsetValidator:
        return cast(BishopOffsetValidator, super().origin_validator)

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BishopTopologyDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   Validating either
                            -   traversal_topology_request.node
                            -   traversal_topology_request.x_step
                            -   traversal_prjection_request.slope
                        fails.
                    -   The node is empty.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           TopologyDecision
        Raises:
            TopologyAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=BishopTopologyPermissionRequest,
            null_exception=BishopTopologyPermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyAuthorizationLoaderException.MSG,
                    err_code=BishopTopologyAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(BishopTopologyPermissionRequest, priming.payload)
        
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=BishopTopologyRequest,
            null_exception=BishopTopologyRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyAuthorizationLoaderException.MSG,
                    err_code=BishopTopologyAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(BishopTopologyRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return BishopTopologyDecision.denial(
                    exception=BishopTopologyAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BishopTopologyAuthorizationLoaderException.MSG,
                        err_code=BishopTopologyAuthorizationLoaderException.ERR_CODE,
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
        # Handle the case that priming is not completed.
        if origin_validation.is_failure:
            # Send the exception chain in the denial.
            return BishopTopologyDecision.denial(
                exception=BishopTopologyAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BishopTopologyAuthorizationLoaderException.MSG,
                    err_code=BishopTopologyAuthorizationLoaderException.ERR_CODE,
                    ex=origin_validation.exception
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        origin = cast(Vector, origin_validation.payload)
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = BishopTopologyRequest(
            origin=origin,
            id=id_table["transaction_id"],
        )
        permission_request = BishopTopologyPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return BishopTopologyDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )