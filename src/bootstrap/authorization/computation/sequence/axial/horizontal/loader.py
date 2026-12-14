# src/bootstrap/authorization/computation/sequence/axial/horizontal/loader.py

"""
Module: bootstrap.authorization.computation.sequence.axial.horizontal.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import HorizontalSequenceDecision
from bootstrap import AxialSequenceAuthorizationLoader
from request import HorizontalSequencePermissionRequest
from util import LoggingLevelRouter


class HorizontalSequenceAuthorizationLoader(
    AxialSequenceAuthorizationLoader[
        HorizontalSequencePermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        vector_validator: VectorValidationService
        axis_projection_authorizer: AxisProjectionAuthorizationLoader
        quadrant_projection_authorizer: QuadrantProjectionAuthorizationLoader
        
    Provides:
        -   def execute(candidate: Any) -> SequenceDecision

    Super Class:
        SequenceAuthorizationLoader
    """
    _vector_validator: VectorValidationService
    _axis_projection_authorizer: AxisProjectionAuthorizationLoader
    _quadrant_projection_authorizer: QuadrantProjectionAuthorizationLoader
    
    def __init__(
            self,
            vector_validator: Optional[VectorValidationService] | None = None,
            axis_projection_authorizer: Optional[AxisProjectionAuthorizationLoader] | None = None,
            quadrant_projection_authorizer: Optional[QuadrantProjectionAuthorizationLoader] | None = None,
    ):
        """
        Args:
            vector_validator: Optional[VectorValidationService]
            axis_projection_authorizer: Optional[AxisProjectionAuthorizationLoader]
            quadrant_projection_authorizer: Optional[QuadrantProjectionAuthorizationLoader]        
        """
        super().__init__()
        self._vector_validator = vector_validator or VectorValidationService()
        self._axis_projection_authorizer = (
                axis_projection_authorizer or AxisProjectionAuthorizationLoader()
        )
        self._quadrant_projection_authorizer = (
                quadrant_projection_authorizer or QuadrantProjectionAuthorizationLoader()
        )
    

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> HorizontalSequenceDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   Validating either
                            -   quadrant_sequence_request.node
                            -   quadrant_sequence_request.x_step
                            -   quadrant_prjection_request.slope
                        fails.
                    -   The node is empty.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           SequenceDecision
        Raises:
            SequenceAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=HorizontalSequencePermissionRequest,
            null_exception=HorizontalSequencePermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(HorizontalSequencePermissionRequest, priming.payload)
        
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=HorizontalSequenceRequest,
            null_exception=HorizontalSequenceRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(HorizontalSequenceRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return HorizontalSequenceDecision.denial(
                    exception=HorizontalSequenceAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                        err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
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
            candidate=applicant.root,
        )
        # Handle the case that applicant.root is unsafe.
        if root_validation.is_failure:
            # Send an exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=root_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        root = cast(VectorNode, root_validation.payload)
        
        # Handle the case that the root does not contain a Vector.
        if root.is_empty:
            # Send an exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequenceAuthorizationLoaderException.MSG,
                    err_code=HorizontalSequenceAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    )
                )
            )
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = HorizontalSequenceRequest(
            root=root,
            id=id_table["transaction_id"],
        )
        permission_request = HorizontalSequencePermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return HorizontalSequenceDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )
        
        # --- PROCESS_THE_VECTTOR_NODE_CANDIDATE_ATTRIBUTE. ---#
        node_validation = self.node_validator.concrete_extractor(
            request=VectorNodeValidationRequest(
                item=VectorNodeCarrier(model=applicant.node),
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the node is flagged.
        if node_validation.is_failure:
            # Send an exception chain in the denial.
            return SequenceDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=node_validation.exception,
                )
            )
        # --- PROCESS_THE_SLOPE_AND_STEP_ATTRIBUTES. ---#
        line_properties = []
        for number in [applicant.x_step, applicant.slope]:
            number_validation = self.number_validator.execute(candidate=number)
            # Handle the case that the number is flagged.
            if number_validation.is_failure:
                # Send an exception chain in the denial.
                return SequenceDecision.denial(
                    exception=SequenceAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SequenceAuthorizationLoaderException.MSG,
                        err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                        ex=number_validation.exception,
                    )
                )
            line_properties.append(cast(int, number_validation.payload))
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        node = cast(VectorNode, node_validation.payload)
        x_step = line_properties[0]
        slope = line_properties[1]
        transaction_id = cast(int, transaction_id_validation.payload)
        permission_id = cast(int, permission_id_validation.payload)
        
        # Handle the case that the node is empty.
        if node.is_empty:
            # Send an exception chain in the denial.
            return SequenceDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    )
                )
            )
        # --- Prepare a transaction approval. ---#
        approved_applicant = SequenceRequest(
            node=node,
            x_step=x_step,
            slope=slope,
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
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=SequencePermissionRequest,
            null_exception=SequencePermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return SequenceDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(SequencePermissionRequest, priming.payload)
        
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant.,
            target_model=SequenceRequest,
            null_exception=SequenceRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return SequenceDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(SequenceRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return SequenceDecision.denial(
                    exception=SequenceAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SequenceAuthorizationLoaderException.MSG,
                        err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                        ex=id_validation.exception
                    )
                )
            values.append(cast(int, id_validation.payload))
        # --- Log the ids. ---#
        id_table = {
            "permission_id": values[0],
            "transaction_id": values[1],
        }
        
        _terminus: Vector
        _projection_request: ProjectionRequest
        _step_function: SpaceProjector
        # --- PROCESS_THE_TERMINUS_ATTRIBUTE. ---#
        terminus_validation = self._vector_node_validator.concrete_extractor.execute(
            candidate=applicant.terminus,
        )
        # Handle the case that applicant.terminus is unsafe.
        if terminus_validation.is_failure:
            # Send an exception chain in the denial.
            return SequenceDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=terminus_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        terminus = cast(VectorNode, terminus_validation.payload)
        
        # Handle the case that the terminus does not contain a Vector.
        if terminus.is_empty:
            # Send an exception chain in the denial.
            return SequenceDecision.denial(
                exception=SequenceAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceAuthorizationLoaderException.MSG,
                    err_code=SequenceAuthorizationLoaderException.ERR_CODE,
                    ex=EmptyVectorNodeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeException.MSG,
                        err_code=EmptyVectorNodeException.ERR_CODE,
                    )
                )
            )
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = SequenceRequest(
            terminus=terminus,
            id=id_table["transaction_id"],
        )
        permission_request = SequencePermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return SequenceDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )