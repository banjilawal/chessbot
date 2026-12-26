# src/production/stream/endpoint/validation/encounter/warning/encounter.py

"""
Module: production.stream.endpoint.validation.encounter.warning.encounter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import ValidationResult
from assurance import EncounterTraceConsumer
from domain import EncounterWarning, EncounterWarningBlueprint, KingToken, Square
from err import (
    CheckmateCombatantException, EncounterCarrierEmptyException,
    EncounterValidationRouterException, EncounterTraceAnalysisNullException,
    EncounterWarningTraceConsumerException
)
from exchange import SquareValidationRequest
from transit import EncounterWarningCarrier, EncounterTraceAnalysis, SquareCarrier
from util import IdFactory, LoggingLevelRouter


class EncounterWarningTraceConsumer(
    EncounterTraceConsumer[EncounterWarning]
):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure an EncounterWarning covered by a SquareEncounterTraceAnalysis 
            is safe.

    Attributes:
        toolkit: EncounterLayerToolkit

    Provides:
        -   def execute(
                    trace_analysis: EncounterTraceAnalysis
            ) -> ValidationResult[EncounterWarningCarrier]

    Super Class:
        TraceConsumer
    """
    
    def __init__(self):
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            trace_analysis: EncounterTraceAnalysis
    ) -> ValidationResult[EncounterWarningCarrier]:
        """
        Assure the properties can assemble a safe EncounterWarningCarrier.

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
             trace_analysis: EncounterTraceAnalysis
        Returns:
            ValidationResult[EncounterWarningCarrier]
        Raises:
            EncounterWarningTraceConsumerException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the traceAnalysis cannot be primed.
        priming = self._toolkit.priming_validator.execute(
            candidate=trace_analysis,
            target_model=EncounterTraceAnalysis,
            null_exception=EncounterTraceAnalysisNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterWarningTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterWarningTraceConsumerException.MSG,
                    err_code=EncounterWarningTraceConsumerException.ERR_CODE,
                    ex=priming.exception
                )
            )
        safe = cast(EncounterTraceAnalysis, priming.authorization_applicant)
        
        if not safe.for_encounter_warning_consumer:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterWarningTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterWarningTraceConsumerException.MSG,
                    err_code=EncounterWarningTraceConsumerException.ERR_CODE,
                    ex=EncounterValidationRouterException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EncounterValidationRouterException.MSG,
                        err_code=EncounterValidationRouterException.ERR_CODE,
                    )
                )
            )
        # Handle the case where the victim is not a CombatantToken   
        if safe.victim_is_combatant:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterWarningTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterWarningTraceConsumerException.MSG,
                    err_code=EncounterWarningTraceConsumerException.ERR_CODE,
                    ex=CheckmateCombatantException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=CheckmateCombatantException.MSG,
                        err_code=CheckmateCombatantException.ERR_CODE,
                    )
                )
            )
        carrier = cast(EncounterWarningCarrier, safe.validation_trace.reference)
        blueprint = carrier.extract_blueprint()
        if blueprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterWarningTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterWarningTraceConsumerException.MSG,
                    err_code=EncounterWarningTraceConsumerException.ERR_CODE,
                    ex=EncounterCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EncounterCarrierEmptyException.MSG,
                        err_code=EncounterCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        danger_zone = blueprint.danger_zone
        if danger_zone is not None:
            danger_zone_validation = self.toolkit.dependency.square.concrete_extractor(
                request=SquareValidationRequest(
                    item=SquareCarrier(model=danger_zone),
                    id=IdFactory.next_id(class_name="SquareValidationRequest"),
                )
            )
            if danger_zone_validation.is_failure:
                # Send the exception chain on failure.
                return ValidationResult.failure(
                    EncounterWarningTraceConsumerException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EncounterWarningTraceConsumerException.MSG,
                        err_code=EncounterWarningTraceConsumerException.ERR_CODE,
                        ex=danger_zone_validation.exception,
                    )
                )
            danger_zone = cast(Square, danger_zone_validation.payload)
            
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        id = safe.id
        current_safe_square = safe.location
        attacker_reward = safe.attacker_reward
        attacker_maneuver = safe.attacker_maneuver
        warning_recipient = cast(KingToken, safe.victim)
        
        # --- Forward the appropriate work product to the caller. ---#
        if safe.validation_trace.recipient_wants_concrete:
            carrier = EncounterWarningCarrier(
                model=EncounterWarning(
                    id=id,
                    danger_zone=danger_zone,
                    current_safe_square=current_safe_square,
                    warning_recipient=warning_recipient,
                    attacker_reward=attacker_reward,
                    attacker_maneuver=attacker_maneuver,
                )
            )
            return ValidationResult.success(carrier)
        
        # Otherwise, the client is a EncounterWarningBuilder that needs a Blueprint.
        carrier = EncounterWarningCarrier(
            blueprint=EncounterWarningBlueprint(
                id=id,
                danger_zone=danger_zone,
                current_safe_square=current_safe_square,
                warning_recipient=warning_recipient,
                attacker_reward=attacker_reward,
                attacker_maneuver=attacker_maneuver,
            )
        )
        return ValidationResult.success(carrier)
    
