# src/transit/route/validation/model/encounter/router.py

"""
Module: transit.route.validation.model.encounter.router
Author: Banji Lawal
Created: 2026-04-03
version: 1.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from assurance import EncounterLayerToolkit
from domain import Encounter
from err import (
    EncounterValidationRouteMissingException, EncounterValidationRouterException,
    RootEncounterModelNullException
)
from production import (
    CheckmateEncounterTraceConsumer, EncounterWarningTraceConsumer,
    KillEncounterTraceConsumer
)
from transit import EncounterCarrier, ModelValidationRouter, RootEncounterModel
from util import LoggingLevelRouter


class EncounterValidationRouter(ModelValidationRouter[Encounter]):
    """
    Role
        - Router

    Responsibilities:
        1.  Route a RootEncounterModel to its appropriate Consumer
            by Carrier type.

    Attributes:
        toolkit: EncounterLayerToolkit
        kill_consumer: KillEncounterTraceConsumer
        checkmate_consumer: CheckmateEncounterTraceConsumer
        encounter_warning_consumer: EncounterWarningTraceConsumer

    Provides:
        -   def execute(model: EncounterModel) -> ValidationResult[EncounterCarrier]

    Super Class:
        ModelValidationRouter
    """
    _kill_consumer: KillEncounterTraceConsumer
    _checkmate_consumer: CheckmateEncounterTraceConsumer
    _encounter_warning_consumer: EncounterWarningTraceConsumer
    
    def __init__(
            self,
            toolkit: Optional[EncounterLayerToolkit]
                     | None = None,
            kill_consumer: Optional[KillEncounterTraceConsumer]
                           | None = None,
            checkmate_consumer: Optional[CheckmateEncounterTraceConsumer]
                                | None = None,
            encounter_warning_consumer: Optional[EncounterWarningTraceConsumer]
                                        | None = None,
    ):
        """
        Args:
            toolkit: Optional[EncounterLayerToolkit]
            kill_consumer: Optional[KillEncounterTraceConsumer]
            checkmate_consumer: Optional[CheckmateEncounterTraceConsumer]
            encounter_warning_consumer: Optional[EncounterWarningTraceConsumer]
        """
        super().__init__(toolkit=toolkit or EncounterLayerToolkit())
        self._kill_consumer = (
                kill_consumer or KillEncounterTraceConsumer()
        )
        self._checkmate_consumer = (
                checkmate_consumer or CheckmateEncounterTraceConsumer()
        )
        self._encounter_warning_consumer = (
                encounter_warning_consumer or EncounterWarningTraceConsumer()
        )
    
    @property
    def toolkit(self) -> EncounterLayerToolkit:
        return cast(EncounterLayerToolkit, super().toolkit)
    
    @LoggingLevelRouter.monitor
    def execute(self, model: RootEncounterModel) -> ValidationResult[EncounterCarrier]:
        """
        Assure a candidate is a safe EncounterCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if any of
                the following occur:
                    -   The router cannot be primed.
                    -   The endpoint cannot consume the model.
                    -   No consumption route exists
            2.  Otherwise, cast the payload and send in the success result.
        Args:
            model: RootEncounterModel
        Returns:
            ValidationResult[EncounterCarrier]
        Raises:
           EncounterValidationRouterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where the router cannot be primed.
        priming = self.toolkit.priming_validator.execute(
            candidate=model,
            target_model=RootEncounterModel,
            null_exception=RootEncounterModelNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationRouterException.MSG,
                    err_code=EncounterValidationRouterException.ERR_CODE,
                    ex=priming.exception,
                )
            )
        # Otherwise get the payload.
        safe = cast(RootEncounterModel, priming.payload)
        
        # --- Route to the appropriate consumer. ---#
        result = ValidationResult.failure(
            EncounterValidationRouterException(
                ex=EncounterValidationRouteMissingException()
            )
        )
        
        # Route to kill_encounter_validation consumers.
        if safe.for_kill_encounter_consumer:
            result = self._kill_consumer.execute(model=safe)
        # Route to checkmate_encounter_validation consumers.
        if safe.for_checkmate_encounter_consumer:
            result = self._checkmate_consumer.execute(model=safe)
        # Route to encounter_warning_validation consumers
        if safe.for_encounter_warning_consumer:
            result = self._encounter_warning_consumer.execute(model=safe)
            
        # Handle the case where the model is not consumed.
        if result.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationRouterException.MSG,
                    err_code=EncounterValidationRouterException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- Send the work product to client. ---#
        carrier = cast(EncounterCarrier, result.payload)
        return ValidationResult.success(carrier)
        




    