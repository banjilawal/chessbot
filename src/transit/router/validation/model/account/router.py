# src/transit/route/validation/model/account/router.py

"""
Module: transit.route.validation.model.account.router
Author: Banji Lawal
Created: 2026-04-03
version: 1.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import AccountTraceAnalysis, ValidationResult
from assurance import AccountLayerToolkit
from domain import Account
from production import HumanAccountTraceConsumer, MachineAccountTraceConsumer
from trace import AccountTrace
from transit import AccountCarrier, ModelValidationRouter
from util import LoggingLevelRouter


class AccountValidationRouter(ModelValidationRouter[Account]):
    """
    Role
        - Router

    Responsibilities:
        1.  Route a RootAccountTrace to its appropriate Consumer
            by Carrier type.

    Attributes:
        toolkit: AccountLayerToolkit
        human_consumer: HumanAccountTraceConsumer
        machine_consumer: MachineAccountTraceConsumer

    Provides:
        -   def execute(model: AccountTrace) -> ValidationResult[AccountCarrier]

    Super Class:
        ValidationRouter
    """
    _human_consumer: HumanAccountTraceConsumer
    _machine_consumer: MachineAccountTraceConsumer
    
    def __init__(
            self,
            toolkit: Optional[AccountLayerToolkit] | None = None,
            human_consumer: Optional[HumanAccountTraceConsumer] | None = None,
            machine_consumer: Optional[MachineAccountTraceConsumer] | None = None,
    ):
        """
        Args:
            toolkit: Optional[AccountLayerToolkit]
            human_consumer: Optional[HumanAccountTraceConsumer]
            machine_consumer: Optional[MachineAccountTraceConsumer]
        """
        super().__init__(toolkit=toolkit or AccountLayerToolkit())
        self._human_consumer = human_consumer or HumanAccountTraceConsumer()
        self._machine_consumer = machine_consumer or MachineAccountTraceConsumer()

    
    @property
    def toolkit(self) -> AccountLayerToolkit:
        return cast(AccountLayerToolkit, super().toolkit)
    
    @LoggingLevelRouter.monitor
    def execute(self, trace_analysis: AccountTraceAnalysis) -> ValidationResult[AccountCarrier]:
        """
        Assure a candidate is a trace AccountCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if any of
                the following occur:
                    -   The router cannot be primed.
                    -   The endpoint cannot consume the model.
                    -   No consumption route exists
            2.  Otherwise, cast the payload and send in the success result.
        Args:
            trace_analysis: AccountTrace
        Returns:
            ValidationResult[AccountCarrier]
        Raises:
           AccountValidationRouterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where the router cannot be primed.
        priming = self.toolkit.priming_validator.execute(
            candidate=trace_analysis,
            target_model=AccountTrace,
            null_exception=AccountTraceNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountValidationRouterException.MSG,
                    err_code=AccountValidationRouterException.ERR_CODE,
                    ex=priming.exception,
                )
            )
        # Otherwise get the payload.
        analysis = cast(AccountTraceAnalysis, priming.payload)
        
        # --- Route to the appropriate consumer. ---#
        result = ValidationResult.failure(
            AccountValidationRouterException(
                ex=AccountValidationRouteMissingException()
            )
        )
        # Route to human_account_validation consumers.
        if analysis.for_human_account_consumer:
            result = self._human_consumer.execute(analysis)
        # Route to the machine_account_validation consumers
        if analysis.for_machine_account_consumer:
            result = self._machine_consumer.execute(analysis)
            
        # Handle the case where the model is not consumed.
        if result.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountValidationRouterException.MSG,
                    err_code=AccountValidationRouterException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- Send the work product to client. ---#
        carrier = cast(AccountCarrier, result.payload)
        return ValidationResult.success(carrier)
        




    