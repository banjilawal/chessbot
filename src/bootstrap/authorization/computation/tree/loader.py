# src/bootstrap/authorization/tree/loader.py

"""
Module: bootstrap.authorization.tree.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import TreeDecision
from bootstrap import ComputationAuthorizationLoader
from domain import VectorNode
from err import (
    EmptyVectorNodeException,
    TreeAuthorizationLoaderException,
    TreePermissionRequestNullException,
    TreeRequestNullException,
)
from microservice import VectorNodeValidationService
from request import TreePermissionRequest, TreeRequest
from util import LoggingLevelRouter


class TreeAuthorizationLoader(
    ComputationAuthorizationLoader[
        TreePermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        node_validator: VectorNodeValidationService
        
    Provides:
        -   def execute(candidate: Any) -> TreeDecision

    Super Class:
        TreeAuthorizationLoader
    """
    _vector_node_validator: VectorNodeValidationService
    
    def __init__(
            self,
            vector_node_validator: Optional[VectorNodeValidationService] | None = None,
    ):
        """
        Args:
        """
        super().__init__()
        self._vector_node_validator = vector_node_validator or VectorNodeValidationService()
        
    @property
    def vector_node_validator(self) -> VectorNodeValidationService:
        return self._vector_node_validator

    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TreeDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   Validating either
                            -   tree_tree_request.node
                            -   tree_tree_request.x_step
                            -   tree_prjection_request.slope
                        fails.
                    -   The node is empty.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           TreeDecision
        Raises:
            TreeAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=TreePermissionRequest,
            null_exception=TreePermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return TreeDecision.denial(
                exception=TreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreeAuthorizationLoaderException.MSG,
                    err_code=TreeAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(TreePermissionRequest, priming.payload)

        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=TreeRequest,
            null_exception=TreeRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return TreeDecision.denial(
                exception=TreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreeAuthorizationLoaderException.MSG,
                    err_code=TreeAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(TreeRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return TreeDecision.denial(
                    exception=TreeAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TreeAuthorizationLoaderException.MSG,
                        err_code=TreeAuthorizationLoaderException.ERR_CODE,
                        ex=id_validation.exception
                    )
                )
            values.append(cast(int, id_validation.payload))
        # --- Log the ids. ---#
        id_table = {
            "permission_id": values[0],
            "transaction_id": values[1],
        }
        
        # --- PROCESS_THE_ROOT_ATTRIBUTE. ---#
        root_validation = self._vector_node_validator.concrete_extractor.execute(
            candidate=applicant.origin,
        )
        # Handle the case that applicant.root is unsafe.
        if root_validation.is_failure:
            # Send an exception chain in the denial.
            return TreeDecision.denial(
                exception=TreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreeAuthorizationLoaderException.MSG,
                    err_code=TreeAuthorizationLoaderException.ERR_CODE,
                    ex=root_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        root = cast(VectorNode, root_validation.payload)
        
        # Handle the case that the root does not contain a Vector.
        if root.is_empty:
            # Send an exception chain in the denial.
            return TreeDecision.denial(
                exception=TreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreeAuthorizationLoaderException.MSG,
                    err_code=TreeAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    )
                )
            )
        
        
          
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = TreeRequest(
            origin=root,
            id=id_table["transaction_id"],
        )
        permission_request = TreePermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return TreeDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )