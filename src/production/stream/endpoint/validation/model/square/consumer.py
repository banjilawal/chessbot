# src/production/stream/endpoint/validation/square/consumer.py

"""
Module: production.stream.endpoint.validation.square.consumer
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import SquareTraceAnalysis, ValidationResult
from assurance import SquareLayerToolkit
from domain import Square
from production import TraceConsumer

from util import LoggingLevelRouter


class PublicSquareTraceConsumer(TraceConsumer[Square]):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Assure a Square covered by a SquareTraceAnalysis is safe.

    Attributes:
        toolkit: SquareLayerToolkit

    Provides:
        -   def execute(trace_analysis: SquareTraceAnalysis) -> ValidationResult[SquareCarrier]

    Super Class:
        TraceConsumer
    """
    
    def __init__(self, toolkit: Optional[SquareLayerToolkit] | None = None):
        super().__init__(toolkit=toolkit or SquareLayerToolkit())
    
    @property
    def toolkit(self) -> SquareLayerToolkit:
        return cast(SquareLayerToolkit, super().toolkit)

    
    @LoggingLevelRouter.monitor
    def execute(self, trace_analysis: SquareTraceAnalysis) -> ValidationResult:
        """
        Certify a SquareCarrier's payload is either a Square or a Blueprint 
        that is safe to use.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The request is either null or not a SquareValidatorRequest.
                    -   The request's payload is either,
                            null
                            not a SquareCarrier
                            an empty SquareCarrier.
                    -   Either the id, board, or coord attributes are flagged unsafe.
            2.  Otherwise, Send a Carrier with the correct type of payload in the success
                result.
        Args:
            trace_analysis: SquareTraceAnalysis
        Returns:
            ValidationResult[SquareCarrier]
        Raises:
            PublicSquareTraceConsumerException
        """
        method = f"{self.__class__.__name__}.execute"
        
        priming = self.toolkit.priming_validator.execute(
            candidate=trace_analysis,
            target_model=SquareTraceAnalysis,
            null_exception=SquareTraceAnalysisNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PublicSquareTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PublicSquareTraceConsumerException.MSG,
                    err_code=PublicSquareTraceConsumerException.ERR_CODE,
                    ex=priming.exception,
                )
            )
        # --- Cast the priming for additional analysis. ---#
        analysis = cast(SquareTraceAnalysis, priming.payload)
        
        # Handle the case where the analysis is for the wrong class.
        if not analysis.for_public_square_consumer:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PublicSquareTraceConsumerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PublicSquareTraceConsumerException.MSG,
                    err_code=PublicSquareTraceConsumerException.ERR_CODE,
                    ex=analysis.exception,
                )
            )
        # --- Extract the trace elements. ---#
        trace = analysis.validation_trace
        id = analysis.id
        name = analysis.name
        state = analysis.state
        board = analysis.board
        coord = analysis.coord
        occupant = analysis.occupant
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#

        # --- Forward the appropriate work product to the caller. ---#
        # The model case
        if validation_trace.recipient_wants_concrete:
            model = Square(
                id=id,
                name=name,
                board=board,
                coord=coord,
            )
            model.occupant = occupant
            model.state = state
            payload = SquareCarrier(model=model)
            return ValidationResult.success(payload)
        # The blueprint case
        payload = SquareCarrier(
            blueprint=SquareBlueprint(
                id=id,
                name=name,
                board=board,
                coord=coord,
                validation_state=state,
                occupant=occupant,
            )
        )
        return ValidationResult.success(payload)