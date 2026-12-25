# src/bootstrap/authorization/tree/offset/loader.py

"""
Module: bootstrap.authorization.tree.offset.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import BatchOffsetDecision
from bootstrap import TreeAuthorizationLoader
from collection import VectorBasis
from domain import Vector, VectorNode
from err import (
    EmptyVectorBasisException, EmptyVectorNodeException, OffsetTreeAuthorizationLoaderException,
    OffsetTreePermissionRequestNullException,
    BatchOffsetRequestNullException
)
from microservice import VectorValidationService
from request import BatchOffsetPermissionRequest, BatchOffsetRequest
from util import LoggingLevelRouter


class OffsetTreeAuthorizationLoader(
    TreeAuthorizationLoader
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        vector_validator: VectorValidationService
        
    Provides:
        -   def execute(candidate: Any) -> OffsetTreeDecision

    Super Class:
        TreeAuthorizationLoader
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
    def execute(self, candidate: Any) -> BatchOffsetDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   Validating either
                            -   offset_tree_request.node
                            -   offset_tree_request.x_step
                            -   offset_prjection_request.slope
                        fails.
                    -   The node is empty.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           OffsetTreeDecision
        Raises:
            OffsetTreeAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=BatchOffsetPermissionRequest,
            null_exception=OffsetTreePermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=OffsetTreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreeAuthorizationLoaderException.MSG,
                    err_code=OffsetTreeAuthorizationLoaderException.ERR_CODE,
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
                exception=OffsetTreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreeAuthorizationLoaderException.MSG,
                    err_code=OffsetTreeAuthorizationLoaderException.ERR_CODE,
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
                    exception=OffsetTreeAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OffsetTreeAuthorizationLoaderException.MSG,
                        err_code=OffsetTreeAuthorizationLoaderException.ERR_CODE,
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
        root_validation = super().vector_node_validator.concrete_extractor.execute(
            candidate=applicant.origin,
        )
        # Handle the case that applicant.root is unsafe.
        if root_validation.is_failure:
            # Send an exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=OffsetTreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreeAuthorizationLoaderException.MSG,
                    err_code=OffsetTreeAuthorizationLoaderException.ERR_CODE,
                    ex=root_validation.exception,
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
                exception=OffsetTreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreeAuthorizationLoaderException.MSG,
                    err_code=OffsetTreeAuthorizationLoaderException.ERR_CODE,
                    ex=basis_validation.exception
                )
            )
        # --- Cast basis for additional processing. ---#
        basis = cast(VectorBasis, basis_validation.payload)
        
        # Handle the case that applicant.basis is empty.
        if basis.is_empty:
            # Send the exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=OffsetTreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreeAuthorizationLoaderException.MSG,
                    err_code=OffsetTreeAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorBasisException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorBasisException.MSG,
                        err_code=EmptyVectorBasisException.ERR_CODE,
                    )
                )
            )
        # --- PROCESS_BASIS_ITEMS. ---#    
        vectors = []
        for item in basis.items:
            # Handle the case that either quantity is unsafe.
            item_validation = self._vector_validator.concrete_extractor.execute(
                candidate=item
            )
            if item_validation.is_failure:
                # Send the exception chain in the denial.
                return BatchOffsetDecision.denial(
                    exception=OffsetTreeAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OffsetTreeAuthorizationLoaderException.MSG,
                        err_code=OffsetTreeAuthorizationLoaderException.ERR_CODE,
                        ex=item_validation.exception
                    )
                )
            vectors.append(cast(Vector, item_validation.payload))

        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        root = cast(VectorNode, root_validation.payload)
        
        # Handle the case that the root does not contain a Vector.
        if root.is_empty:
            # Send an exception chain in the denial.
            return BatchOffsetDecision.denial(
                exception=OffsetTreeAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreeAuthorizationLoaderException.MSG,
                    err_code=OffsetTreeAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    )
                )
            )
          
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = BatchOffsetRequest(
            origin=root,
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