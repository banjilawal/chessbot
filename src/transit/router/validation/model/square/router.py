# src/transit/route/validation/model/square/router.py

"""
Module: transit.route.validation.model.square.router
Author: Banji Lawal
Created: 2026-04-03
version: 1.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from assurance import (
    HomeSquareTraceConsumer, PublicSquareTraceConsumer, SquareLayerToolkit
)
from domain import Square
from err import RootSquareModelNullException, SquareValidationRouteMissingException, SquareValidationRouterException
from transit import RootSquareModel, SquareCarrier, ValidationRouter
from util import LoggingLevelRouter


class SquareValidationRouter(ValidationRouter[Square]):
    """
    Role
        - Router

    Responsibilities:
        1.  Route a RootSquareModel to its appropriate Consumer
            by Carrier type.

    Attributes:
        toolkit: SquareLayerToolkit
        home_consumer: HomeSquareTraceConsumer
        public_consumer: PublicSquareTraceConsumer

    Provides:
        -   def execute(model: RootSquareModel) -> ValidationResult[SquareCarrier]

    Super Class:
        ValidationRouter
    """
    _home_consumer: HomeSquareTraceConsumer
    _public_consumer: PublicSquareTraceConsumer
    
    def __init__(
            self,
            toolkit: Optional[SquareLayerToolkit] | None = None,
            home_consumer: Optional[HomeSquareTraceConsumer] | None = None,
            public_consumer: Optional[PublicSquareTraceConsumer] | None = None,
    ):
        """
        Args:
            toolkit: Optional[SquareLayerToolkit]
            home_consumer: Optional[HomeSquareTraceConsumer]
            public_consumer: Optional[PublicSquareTraceConsumer]
        """
        super().__init__(toolkit=toolkit or SquareLayerToolkit())
        self._home_consumer = home_consumer or HomeSquareTraceConsumer()
        self._public_consumer = public_consumer or PublicSquareTraceConsumer()
    
    @property
    def toolkit(self) -> SquareLayerToolkit:
        return cast(SquareLayerToolkit, super().toolkit)
    
    @LoggingLevelRouter.monitor
    def execute(self, model: RootSquareModel) -> ValidationResult[SquareCarrier]:
        """
        Assure a candidate is a safe SquareCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if any of
                the following occur:
                    -   The router cannot be primed.
                    -   The endpoint cannot consume the model.
                    -   No consumption route exists
            2.  Otherwise, cast the payload and send in the success result.
        Args:
            model: RootSquareModel
        Returns:
            ValidationResult[SquareCarrier]
        Raises:
           SquareValidationRouterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where the router cannot be primed.
        priming = self.toolkit.priming_validator.execute(
            candidate=model,
            target_model=RootSquareModel,
            null_exception=RootSquareModelNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationRouterException.MSG,
                    err_code=SquareValidationRouterException.ERR_CODE,
                    ex=priming.exception,
                )
            )
        # Otherwise get the payload.
        safe = cast(RootSquareModel, priming.payload)
        
        # --- Route to the appropriate consumer. ---#
        result = ValidationResult.failure(
            SquareValidationRouterException(
                        ex=SquareValidationRouteMissingException()
            )
        )
        
        # Route to home_square_validation consumers.
        if safe.for_home_square_consumer:
            result = self._home_consumer.execute(model=safe)
        # Route all other square_validation consumers.
        if safe.for_public_square_consumer:
            result = self._public_consumer.execute(model=safe)
            
        # Handle the case where the model is not consumed.
        if result.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationRouterException.MSG,
                    err_code=SquareValidationRouterException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- Send the work product to client. ---#
        carrier = cast(SquareCarrier, result.payload)
        return ValidationResult.success(carrier)
        




    