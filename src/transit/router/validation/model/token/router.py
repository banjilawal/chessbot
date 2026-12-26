# src/transit/route/validation/model/token/router.py

"""
Module: transit.route.validation.model.token.router
Author: Banji Lawal
Created: 2026-04-03
version: 1.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from assurance import TokenLayerToolkit
from domain import Token
from err import TokenModelNullException, TokenValidationRouteMissingException, TokenValidationRouterException
from production import CombatantTokenTraceConsumer, KingTokenTraceConsumer, PawnTokenTraceConsumer
from transit import ModelValidationRouter, TokenCarrier, TokenModel
from util import LoggingLevelRouter


class TokenValidationRouter(ModelValidationRouter[Token]):
    """
    Role
        - Router

    Responsibilities:
        1.  Route a RootTokenModel to its appropriate Consumer
            by Carrier type.

    Attributes:
        toolkit: TokenLayerToolkit
        pawn_consumer: PawnTokenTraceConsumer
        king_consumer: KingTokenTraceConsumer
        combatant_consumer: CombatantTokenTraceConsumer

    Provides:
        -   def execute(model: TokenModel) -> ValidationResult[TokenCarrier]

    Super Class:
        ModelValidationRouter
    """
    _pawn_consumer: PawnTokenTraceConsumer
    _king_consumer: KingTokenTraceConsumer
    _combatant_consumer: CombatantTokenTraceConsumer
    
    def __init__(
            self,
            toolkit: Optional[TokenLayerToolkit] | None = None,
            pawn_consumer: Optional[PawnTokenTraceConsumer] | None = None,
            king_consumer: Optional[KingTokenTraceConsumer] | None = None,
            combatant_consumer: Optional[CombatantTokenTraceConsumer] | None = None,
    ):
        """
        Args:
            pawn_consumer: Optional[PawnTokenTraceConsumer]
            king_consumer: Optional[KingTokenTraceConsumer]
            combatant_consumer: Optional[CombatantTokenTraceConsumer]
            toolkit: Optional[TokenLayerToolkit]
        """
        super().__init__(toolkit=toolkit or TokenLayerToolkit())
        self._pawn_consumer = pawn_consumer or PawnTokenTraceConsumer()
        self._king_consumer = king_consumer or KingTokenTraceConsumer()
        self._combatant_consumer = combatant_consumer or CombatantTokenTraceConsumer()

    
    @property
    def toolkit(self) -> TokenLayerToolkit:
        return cast(TokenLayerToolkit, super().toolkit)
    
    @LoggingLevelRouter.monitor
    def execute(self, model: TokenModel) -> ValidationResult[TokenCarrier]:
        """
        Assure a candidate is a safe TokenCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if any of
                the following occur:
                    -   The router cannot be primed.
                    -   The endpoint cannot consume the model.
                    -   No consumption route exists
            2.  Otherwise, cast the payload and send in the success result.
        Args:
            model: RootTokenModel
        Returns:
            ValidationResult[TokenCarrier]
        Raises:
           TokenValidationRouterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where the router cannot be primed.
        priming = self.toolkit.priming_validator.execute(
            candidate=model,
            target_model=TokenModel,
            null_exception=TokenModelNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                TokenValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TokenValidationRouterException.MSG,
                    err_code=TokenValidationRouterException.ERR_CODE,
                    ex=priming.exception,
                )
            )
        # Otherwise get the payload.
        safe = cast(TokenModel, priming.payload)
        
        # --- Route to the appropriate consumer. ---#
        result = ValidationResult.failure(
            TokenValidationRouterException(
                ex=TokenValidationRouteMissingException()
            )
        )
        
        # Route to combatant_token_validation consumers.
        if safe.for_combatant_token_consumer:
            result = self._combatant_consumer.execute(model=safe)
        # Route to pawn_token_validation consumers.
        if safe.for_pawn_token_consumer:
            result = self._pawn_consumer.execute(model=safe)
        # Route to the king_token_validation consumers
        if safe.for_king_token_consumer:
            result = self._king_consumer.execute(model=safe)
            
        # Handle the case where the model is not consumed.
        if result.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                TokenValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TokenValidationRouterException.MSG,
                    err_code=TokenValidationRouterException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- Send the work product to client. ---#
        carrier = cast(TokenCarrier, result.payload)
        return ValidationResult.success(carrier)
        




    