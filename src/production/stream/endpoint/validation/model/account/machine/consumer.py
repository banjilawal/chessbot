# src/production/stream/endpoint/validation/account/machine/consumer.py

"""
Module: production.stream.endpoint.validation.account.machine.consumer
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import AccountTraceAnalysis, MachineAccountTraceAnalysis, ValidationResult
from domain import MachineAccount, MachineAccountBlueprint
from production import AccountTraceConsumer
from transit import MachineAccountCarrier
from util import LoggingLevelRouter


class MachineAccountTraceConsumer(
    AccountTraceConsumer[MachineAccount]
):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure a MachineAccount covered by a SquareAccountTraceAnalysis is safe.

    Attributes:
        toolkit: AccountLayerToolkit

    Provides:
        -   def execute(
                    trace_analysis: AccountTraceAnalysis
            ) -> ValidationResult[MachineAccountCarrier]

    Super Class:
        AccountTraceConsumer
    """
    
    def __init__(self):
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            trace_analysis: AccountTraceAnalysis,
    ) -> ValidationResult[MachineAccountCarrier]:
        """
        Assure the properties can assemble a safe MachineAccountCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the
                following occur.
                    -   The consumer cannot be primed.
                    -   The traceAnalysis is not meant for the consumer. 
                    -   the victim is a KingToken.
                    -   The location is not consistent.
            2.  Otherwise, Send a Carrier with the correct type of payload in
                the success result.
        Args:
             trace_analysis: AccountTraceAnalysis
        Returns:
            ValidationResult[MachineAccountCarrier]
        Raises:
            MachineAccountTraceConsumerException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the traceAnalysis cannot be primed.
        priming = self._toolkit.priming_validator.execute(
            candidate=trace_analysis,
            target_model=AccountTraceAnalysis,
            null_exception=AccountTraceAnalysisNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                MachineAccountTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=MachineAccountTraceConsumerException.MSG,
                    err_code=MachineAccountTraceConsumerException.ERR_CODE,
                    ex=priming.exception
                )
            )
        analysis = cast(MachineAccountTraceAnalysis, priming.payload)
        if not analysis.for_machine_account_consumer:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                MachineAccountTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=MachineAccountTraceConsumerException.MSG,
                    err_code=MachineAccountTraceConsumerException.ERR_CODE,
                    ex=AccountValidationRouterException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountValidationRouterException.MSG,
                        err_code=AccountValidationRouterException.ERR_CODE,
                    )
                )
            )
        # --- Extract the downstream trace elements for validation. ---#
        machine_name = analysis.name

        validation = self.toolkit.identity_service.validate_name(
            candidate=machine_name
        )
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                MachineAccountTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=MachineAccountTraceConsumerException.MSG,
                    err_code=MachineAccountTraceConsumerException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        id = analysis.id
        name = cast(str, validation.payload)
        
        # --- Forward the appropriate work product to the caller. ---#
        if analysis.recipient_wants_concrete:
            concrete = MachineAccount(
                id=id,
                name=name,
            )
            payload = MachineAccountCarrier(concrete=concrete)
            return ValidationResult.success(payload)
        # Otherwise, the client is a MachineAccountBuilder that needs a Blueprint.
        blueprint = MachineAccountBlueprint(
            id=id,
            name=name,
        )
        payload = MachineAccountCarrier(blueprint=blueprint)
        return ValidationResult.success(payload)
    
