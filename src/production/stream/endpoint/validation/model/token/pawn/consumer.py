# src/production/stream/endpoint/validation/token/consumer.py

"""
Module: production.stream.endpoint.validation.token.consumer
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import CombatantTokenTraceAnalysis, TokenTraceAnalysis, ValidationResult
from domain import PawnToken
from production import CombatantTokenTraceConsumer, TokenTraceConsumer
from transit import CombatantTokenCarrier, PawnTokenCarrier
from util import LoggingLevelRouter


class PawnTokenTraceConsumer(
    TokenTraceConsumer[
        PawnToken
    ]
):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure a PawnToken covered by a TokenTraceAnalysis is safe.

    Attributes:
        combatant_consumer: CombatantTokenTraceConsumer

    Provides:
        -   def execute(
                    trace_analysis: TokenTraceAnalysis
            ) -> ValidationResult[PawnTokenCarrier]

    Super Class:
        TraceConsumer
    """
    
    _combatant_consumer: CombatantTokenTraceConsumer
    
    def __init__(
            self,
            combatant_consumer: Optional[CombatantTokenTraceConsumer] | None = None
    ):
        """
        Args:
            combatant_consumer: Optional[CombatantTokenTraceConsumer]
        """
        super().__init__()
        self._combatant_consumer = combatant_consumer or CombatantTokenTraceConsumer()
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            trace_analysis: TokenTraceAnalysis,
    ) -> ValidationResult[PawnTokenCarrier]:
        """
        Assure the properties can assemble a safe PawnTokenCarrier.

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
             trace_analysis: TokenTraceAnalysis
        Returns:
            ValidationResult[PawnTokenCarrier]
        Raises:
            PawnTokenTraceConsumerException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- PREPROCESS_THE_TRACEANALYSIS ---#
        priming = self._toolkit.priming_validator.execute(
            candidate=trace_analysis,
            target_model=TokenTraceAnalysis,
            null_exception=TokenTraceAnalysisNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PawnTokenTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnTokenTraceConsumerException.MSG,
                    err_code=PawnTokenTraceConsumerException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- RUN_THE_COMBATANT_TOKEN_VALIDATION_PROCESS. ---#
        original = cast(TokenTraceAnalysis, priming.payload)
        consumption_result = self._combatant_consumer.execute(trace_analysis=original)
        
        # Handle the case where traceAnalysis cannot be consumed.
        if consumption_result.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PawnTokenTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnTokenTraceConsumerException.MSG,
                    err_code=PawnTokenTraceConsumerException.ERR_CODE,
                    ex=consumption_result.exception
                )
            )
        reference = cast(CombatantTokenCarrier, consumption_result.payload)
        if not isinstance(reference, PawnTokenCarrier):
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PawnTokenTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnTokenTraceConsumerException.MSG,
                    err_code=PawnTokenTraceConsumerException.ERR_CODE,
                    ex=TypeError(
                        f"Expected PawnTokenCarrier received "
                        f"CombatantTokenCarrier instead."
                    )
                )
            )
        carrier = cast(PawnTokenCarrier, reference)
        blueprint = carrier.extract_blueprint()
        # Handle the case where the blueprint is null.
        if blueprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PawnTokenTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnTokenTraceConsumerException.MSG,
                    err_code=PawnTokenTraceConsumerException.ERR_CODE,
                    ex=TokenCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TokenCarrierEmptyException.MSG,
                        err_code=TokenCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        analysis = CombatantTokenTraceAnalysis(
            id=original.id,
            team=original.team,
            footstep=original.footstep,
            formation=original.formation,
            deployment=original.deployment,
            home_square=original.home_square,
            validation_trace=original.validation_trace,
            readiness=blueprint.readiness,
            captor=blueprint.captor,
        )
        # --- START_PROMOTION_STATE_VALIDATION_PROCESS ---#
        promotion_state_validation = self.toolkit.priming_validator.execute(
            candidate=blueprint.promotion_state,
            target_model=PromotionState,
            null_exception=PromotionStateNullException(),
        )
        if promotion_state_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PawnTokenTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnTokenTraceConsumerException.MSG,
                    err_code=PawnTokenTraceConsumerException.ERR_CODE,
                    ex=promotion_state_validation.exception,
                )
            )
        # --- START_THE_PROMOTION_PERSONA_VALIDATION_PROCESS ---#
        promotion_persona_validation = self.toolkit.priming_validator.execute(
            candidate=blueprint.promotion_persona,
            target_model=Persona,
            null_exception=PersonaNullException(),
        )
        if promotion_persona_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PawnTokenTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnTokenTraceConsumerException.MSG,
                    err_code=PawnTokenTraceConsumerException.ERR_CODE,
                    ex=promotion_persona_validation.exception,
                )
            )
        # --- START_THE_RANK_VALIDATION_PROCESS ---#
        rank_validation = self.toolkit.dependency.rank.concrete_extractor(
            request=RankValidationRequest(
                item=RankCarrier(model=blueprint.rank),
                id=IdFactory.next_id(class_name="RankValidationRequest")
            )
        )
        # Handle the case where the rank is not safe.
        if rank_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PawnTokenTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnTokenTraceConsumerException.MSG,
                    err_code=PawnTokenTraceConsumerException.ERR_CODE,
                    ex=rank_validation.exception,
                )
            )
        # --- RUN_THE_PROMOTION_INCONSISTENCY_CHECK. ---#
        # Handle the case where a promotion inconsistency occurs.
        if blueprint.promotion_is_not_consistent:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PawnTokenTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PawnTokenTraceConsumerException.MSG,
                    err_code=PawnTokenTraceConsumerException.ERR_CODE,
                    ex=PawnTokenPromotionConsistencyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=PawnTokenPromotionConsistencyException.MSG,
                        err_code=PawnTokenPromotionConsistencyException.ERR_CODE,
                    )
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        promotion_persona = cast(Persona, promotion_persona_validation.payload)
        promotion_state = cast(PromotionState, promotion_state_validation.payload)
        rank = self._make_rank(promotion_persona)
        
        # --- FORWARD_THE_APPROPRIATE_WORK_PRODUCT_TO_THE_CALLER. ---#

        # The client wants a safe PawnToken.
        if safe.validation_trace.reference.has_model:
            model = PawnToken(
                id=safe.id,
                footstep=safe.footstep,
                team=safe.team,
                formation=safe.formation,
                home_square=safe.home_square,
            )
            # Update the mutatable fields.
            model.rank = rank
            model.captor = safe.captor
            model.readiness = safe.readiness
            model.promotion_state = promotion_state
            model.deployment = safe.deployment
            carrier = PawnTokenCarrier(model=model)
            return ValidationResult.success(carrier)        
        # Otherwise, the client is a TokenBuilder that needs a Blueprint.
        carrier = PawnTokenCarrier(
            blueprint=PawnTokenBlueprint(
                id=safe.id,
                team=safe.team,
                captor=safe.captor,
                footstep=safe.footstep,
                readiness=safe.readiness,
                formation=safe.formation,
                deployment=safe.deployment,
                home_square=safe.home_square,
                promotion_state=promotion_state,
                promotion_persona=promotion_persona,
                rank=rank,
            )
        )
        return ValidationResult.success(carrier)
        
        # --- FORWARD_THE_APPROPRIATE_WORK_PRODUCT_TO_THE_CALLER. ---#
        
        # The client wants a safe CombatantToken.
        if extract.recipient_wants_concrete:
            model = CombatantToken(
                id=safe.id,
                team=safe.team,
                footstep=safe.footstep,
                formation=safe.formation,
                home_square=safe.home_square,
            )
            # Update the mutatable fields.
            model.captor = captor
            model.readiness = readiness
            model.deployment = safe.deployment
            payload = CombatantTokenCarrier(model=model)
            return ValidationResult.success(payload)
        # Otherwise, the client is a TokenBuilder that needs a Blueprint.
        blueprint = CombatantTokenBlueprint(
            id=safe.id,
            team=safe.team,
            footstep=safe.footstep,
            formation=safe.formation,
            home_square=safe.home_square,
            deployment=safe.deployment,
            captor=captor,
            readiness=readiness,
        )
        blueprint.mark_as_validated()
        payload = CombatantTokenCarrier(blueprint=blueprint)
        return ValidationResult.success(payload)
    
    @LoggingLevelRouter.monitor
    def _make_rank(self, persona: Persona) -> Rank:
        if persona == Persona.BISHOP:
            return Bishop()
        if persona == Persona.KNIGHT:
            return Knight()
        if persona == Persona.ROOK:
            return Rook()
        if persona == Persona.QUEEN:
            return Queen()
        return Pawn()