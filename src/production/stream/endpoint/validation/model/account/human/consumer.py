# src/production/stream/endpoint/validation_trace/account/human/consumer.py

"""
Module: production.stream.endpoint.validation_trace.account.human.consumer
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Dict, cast

from artifcat import AccountTraceAnalysis, HumanAccountTraceAnalysis, ValidationResult
from domain import HumanAccount, HumanAccountBlueprint
from err import AccountCarrierEmptyException
from production import AccountTraceConsumer
from trace import HumanAccountTrace
from transit import HumanAccountCarrier
from util import LoggingLevelRouter


class HumanAccountTraceConsumer(
    AccountTraceConsumer[HumanAccount]
):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure a HumanAccountCarrier and contents are safe to use.

    Attributes:
        toolkit: AccountLayerToolkit

    Provides:
        -   def execute(
                        validation_trace: HumanAccountTrace
            ) -> ValidationResult[HumanAccountCarrier]

    Super Class:
        AccountTraceConsumer
    """
    
    def __init__(self):
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, trace_analysis: AccountTraceAnalysis) -> ValidationResult:
        """
        Assure the properties can assemble a safe HumanAccountCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the
                following occur.
                    -   The consumer cannot be primed.
                    -   The validation_trace is not meant for the consumer. 
                    -   the victim is a KingToken.
                    -   The location is not consistent.
            2.  Otherwise, Send a Carrier with the correct type of payload in
                the success result.
        Args:
             trace_analysis: HumanAccountTrace
        Returns:
            ValidationResult[HumanAccountCarrier]
        Raises:
            HumanAccountTraceConsumerException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the validation_trace cannot be primed.
        priming = self._toolkit.priming_validator.execute(
            candidate=trace_analysis,
            target_model=HumanAccountTrace,
            null_exception=HumanAccountTraceNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                HumanAccountTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HumanAccountTraceConsumerException.MSG,
                    err_code=HumanAccountTraceConsumerException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the priming for additional analysis. ---#
        analysis = cast(HumanAccountTraceAnalysis, priming.payload)
        
        # Handle the case where the analysis is for the wrong class.
        if not analysis.for_human_account_consumer:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                HumanAccountTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HumanAccountTraceConsumerException.MSG,
                    err_code=HumanAccountTraceConsumerException.ERR_CODE,
                    ex=AccountValidationRouterException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountValidationRouterException.MSG,
                        err_code=AccountValidationRouterException.ERR_CODE,
                    )
                )
            )
        trace = analysis.validation_trace
        
        # Handle the case where the reference is faulty
        reference_validation = priming = self._toolkit.priming_validator.execute(
            candidate=trace.reference,
            target_model=HumanAccountCarrier,
            null_exception=HumanAccountCarrierNullException(),
        )
        if reference_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                HumanAccountTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HumanAccountTraceConsumerException.MSG,
                    err_code=HumanAccountTraceConsumerException.ERR_CODE,
                    ex=reference_validation.exception
                )
            )
        reference = cast(HumanAccountCarrier, reference_validation.payload)
        fingerprint = reference.extract_blueprint()

        # Handle the case where the fingerprint is null.
        if fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                HumanAccountTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HumanAccountTraceConsumerException.MSG,
                    err_code=HumanAccountTraceConsumerException.ERR_CODE,
                    ex=AccountCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountCarrierEmptyException.MSG,
                        err_code=AccountCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # --- Extract the downstream trace elements for validation. ---#
        safe_value: Dict[str, str] = {}
        candidate_table = fingerprint.string_property_dict
        for key in candidate_table.keys():
            validation = self.toolkit.identity_service.validate_name(
                candidate=candidate_table[key]
            )
            if validation.is_failure:
                # Send the exception chain on failure.
                return ValidationResult.failure(
                    HumanAccountTraceConsumerException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=HumanAccountTraceConsumerException.MSG,
                        err_code=HumanAccountTraceConsumerException.ERR_CODE,
                        ex=validation.exception,
                    )
                )
            safe_value[key] = cast(str, validation.payload)
            
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        id = analysis.verified_fields["id"]
        firstname = safe_value["firstname"]
        lastname = safe_value["lastname"]
        email = safe_value["email"]
        
        # --- Forward the appropriate work product to the caller. ---#
        if trace.recipient_wants_concrete:
            concrete = HumanAccount(
                id=id,
                firstname=firstname,
                lastname=lastname,
                email=email,
            )
            payload = HumanAccountCarrier(concrete=concrete)
            return ValidationResult.success(payload)
        # Otherwise, the client is a HumanAccountBuilder that needs a Blueprint.
        blueprint = HumanAccountBlueprint(
            id=id,
            firstname=firstname,
            lastname=lastname,
            email=email,
        )
        payload = HumanAccountCarrier(blueprint=blueprint)
        return ValidationResult.success(payload)
    
