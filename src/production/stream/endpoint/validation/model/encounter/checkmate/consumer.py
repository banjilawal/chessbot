# src/production/stream/endpoint/validation/encounter/checkmate/encounter.py

"""
Module: production.stream.endpoint.validation.encounter.checkmate.encounter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import ValidationResult
from assurance import EncounterTraceConsumer
from domain import CheckmateEncounter, CheckmateEncounterBlueprint, KingToken
from err import (
    CheckmateCombatantException, EncounterValidationRouterException,
    CheckmateEncounterTraceConsumerException,
    EncounterTraceAnalysisNullException
)
from transit import CheckmateEncounterCarrier, EncounterTraceAnalysis
from util import LoggingLevelRouter


class CheckmateEncounterTraceConsumer(
    EncounterTraceConsumer[CheckmateEncounter]
):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure a CheckmateEncounter covered by a SquareEncounterTraceAnalysis is safe.

    Attributes:
        toolkit: EncounterLayerToolkit

    Provides:
        -   def execute(
                    trace_analysis: EncounterTraceAnalysis
            ) -> ValidationResult[CheckmateEncounterCarrier]

    Super Class:
        TraceConsumer
    """
    
    def __init__(self):
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            trace_analysis: EncounterTraceAnalysis
    ) -> ValidationResult[CheckmateEncounterCarrier]:
        """
        Assure the properties can assemble a safe CheckmateEncounterCarrier.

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
            ValidationResult[CheckmateEncounterCarrier]
        Raises:
            CheckmateEncounterTraceConsumerException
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
                CheckmateEncounterTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=CheckmateEncounterTraceConsumerException.MSG,
                    err_code=CheckmateEncounterTraceConsumerException.ERR_CODE,
                    ex=priming.exception
                )
            )
        safe = cast(EncounterTraceAnalysis, priming.authorization_applicant)
        
        if not safe.for_checkmate_encounter_consumer:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                CheckmateEncounterTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=CheckmateEncounterTraceConsumerException.MSG,
                    err_code=CheckmateEncounterTraceConsumerException.ERR_CODE,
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
                CheckmateEncounterTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=CheckmateEncounterTraceConsumerException.MSG,
                    err_code=CheckmateEncounterTraceConsumerException.ERR_CODE,
                    ex=CheckmateCombatantException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=CheckmateCombatantException.MSG,
                        err_code=CheckmateCombatantException.ERR_CODE,
                    )
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        id = safe.id
        location = safe.location
        attacker_reward = safe.attacker_reward
        attacker_maneuver = safe.attacker_maneuver
        victim = cast(KingToken, safe.victim)
        
        # --- Forward the appropriate work product to the caller. ---#
        if safe.validation_trace.recipient_wants_concrete:
            carrier = CheckmateEncounterCarrier(
                model=CheckmateEncounter(
                    id=id,
                    victim=victim,
                    location=location,
                    attacker_reward=attacker_reward,
                    attacker_maneuver=attacker_maneuver,
                )
            )
            return ValidationResult.success(carrier)

        # Otherwise, the client is a CheckmateEncounterBuilder that needs a Blueprint.
        carrier = CheckmateEncounterCarrier(
            blueprint=CheckmateEncounterBlueprint(
                id=id,
                victim=victim,
                location=location,
                attacker_reward=attacker_reward,
                attacker_maneuver=attacker_maneuver,
            )
        )
        return ValidationResult.success(carrier)
    
