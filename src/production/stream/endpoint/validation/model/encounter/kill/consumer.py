# src/production/stream/endpoint/validation/encounter/kill/encounter.py

"""
Module: production.stream.endpoint.validation.encounter.kill.encounter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import ValidationResult
from assurance import EncounterTraceConsumer
from domain import CombatantToken, KillEncounter, KillEncounterBlueprint
from err import (
    EncounterValidationRouterException, EncounterLocationMismatchException,
    KillEncounterTraceConsumerException, KillKingException,
    EncounterTraceAnalysisNullException
)
from transit import KillEncounterCarrier, EncounterTraceAnalysis
from util import LoggingLevelRouter


class KillEncounterTraceConsumer(
    EncounterTraceConsumer[KillEncounter]
):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure a KillEncounter covered by a SquareEncounterTraceAnalysis is safe.

    Attributes:
        toolkit: EncounterLayerToolkit

    Provides:
        -   def execute(trace_analysis: EncounterTraceAnalysis) -> ValidationResult[EncounterCarrier]

    Super Class:
        TraceConsumer
    """
    
    def __init__(self):
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            trace_analysis: EncounterTraceAnalysis
    ) -> ValidationResult[KillEncounterCarrier]:
        """
        Assure the properties can assemble a safe KillEncounterCarrier.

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
            ValidationResult[KillEncounterCarrier]
        Raises:
            KillEncounterTraceConsumerException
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
                KillEncounterTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KillEncounterTraceConsumerException.MSG,
                    err_code=KillEncounterTraceConsumerException.ERR_CODE,
                    ex=priming.exception
                )
            )
        safe = cast(EncounterTraceAnalysis, priming.authorization_applicant)
        
        if not safe.for_kill_encounter_consumer:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                KillEncounterTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KillEncounterTraceConsumerException.MSG,
                    err_code=KillEncounterTraceConsumerException.ERR_CODE,
                    ex=EncounterValidationRouterException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EncounterValidationRouterException.MSG,
                        err_code=EncounterValidationRouterException.ERR_CODE,
                    )
                )
            )
        # Handle the case where the victim is not a CombatantToken   
        if safe.victim_is_king:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                KillEncounterTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KillEncounterTraceConsumerException.MSG,
                    err_code=KillEncounterTraceConsumerException.ERR_CODE,
                    ex=KillKingException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KillKingException.MSG,
                        err_code=KillKingException.ERR_CODE,
                    )
                )
            )
        # Handle the case where the kill_location and maneuver.destination are mismatched.
        if safe.location != safe.attacker_maneuver.destination:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                KillEncounterTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KillEncounterTraceConsumerException.MSG,
                    err_code=KillEncounterTraceConsumerException.ERR_CODE,
                    ex=EncounterLocationMismatchException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EncounterLocationMismatchException.MSG,
                        err_code=EncounterLocationMismatchException.ERR_CODE,
                    )
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        id = safe.id
        location = safe.location
        attacker_reward = safe.attacker_reward
        attacker_maneuver = safe.attacker_maneuver
        victim = cast(CombatantToken, safe.victim)
        
        # --- Forward the appropriate work product to the caller. ---#
        if safe.validation_trace.recipient_wants_concrete:
            carrier = KillEncounterCarrier(
                model=KillEncounter(
                    id=id,
                    victim=victim,
                    location=location,
                    attacker_reward=attacker_reward,
                    attacker_maneuver=attacker_maneuver,
                )
            )
            return ValidationResult.success(carrier)
        # Otherwise, the client is a KillEncounterBuilder that needs a Blueprint.
        carrier = KillEncounterCarrier(
            blueprint=KillEncounterBlueprint(
                id=id,
                victim=victim,
                location=location,
                attacker_reward=attacker_reward,
                attacker_maneuver=attacker_maneuver,
            )
        )
        return ValidationResult.success(carrier)
    
