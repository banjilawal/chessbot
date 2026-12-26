# src/production/stream/source/model/account/analyzer.py

"""
Module: production.stream.source.model.account.source
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import AccountTraceAnalysis, ValidationResult
from assurance import AccountLayerToolkit
from bootstrap import AccountValidationLoader
from domain import Account
from err.null.transit.carrier.model.player import AccountCarrierNullException
from production import ModelValidationTracer
from trace import AccountTrace, TokenTrace
from transit import AccountCarrier, HumanAccountCarrier
from util import LoggingLevelRouter


class AccountTracer(
    ModelValidationTracer[
        Account
    ]
):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Runs safety checks on Account super class, then send a 
            AccountTraceAnalysis for additional processing.

    Attributes:
        loader: AccountLoader

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[AccountTraceAnalysis]

    Super Class:
        ValidationSource
    """
    
    def __init__(
            self,
            loader: Optional[AccountValidationLoader] | None = None
    ):
        """
        Args:
            loader: Optional[AccountLoader]
        """
        super().__init__(loader=loader or AccountValidationLoader())
    
    @property
    def loader(self) -> AccountValidationLoader:
        return cast(AccountValidationLoader, super().loader)
    
    @property
    def toolkit(self) -> AccountLayerToolkit:
        return self.loader.toolkit
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[AccountTraceAnalysis]:
        """
        Assure a candidate's properties are reference for a Account

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The Loader fails.
                    -   Account, Formation, Deployment, id, or HomeTeam are flagged.
                    -   The position_table_generator fails.
            2.  Otherwise, send a AccountTraceAnalysis in the success result.
        Args:
            candidate: Any
        Returns:
           ValidationResult[AccountTraceAnalysis]
        Raises:
            AccountTracerException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate)
        if bootstrap.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountTracerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountTracerException.MSG,
                    err_code=AccountTracerException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Get the Trace and Blueprint for additional processing. ---#
        validation_trace = cast(AccountTrace, bootstrap.payload)
        
        # Handle the case where trace has a malformed reference.
        carrier_validation = self.toolkit.priming_validator.execute(
            candidate=validation_trace.reference,
            target_model=AccountCarrier,
            null_exception=AccountCarrierNullException()
        )
        if carrier_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountTracerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountTracerException.MSG,
                    err_code=AccountTracerException.ERR_CODE,
                    ex=carrier_validation.exception,
                )
            )
        reference = cast(AccountCarrier, carrier_validation.payload)
        fingerprint = reference.extract_blueprint()
        
        # Handle the case where the blueprint is null
        if fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountTracerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountTracerException.MSG,
                    err_code=AccountTracerException.ERR_CODE,
                    ex=AccountCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountCarrierEmptyException.MSG,
                        err_code=AccountCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # --- PROCESS_THE_ID_ATTRIBUTE. ---#
        id_validation = self.toolkit.blueprint_id_extractor.execute(
            candidate=fingerprint,
            blueprint_owner_name=fingerprint.domain_class_name,
            blueprint_type=self.toolkit.types.blueprint,
            blueprint_null_exception=self.toolkit.nulls.blueprint,
        )
        # Handle the case where any id in the blueprint is flagged.
        if id_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountTracerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountTracerException.MSG,
                    err_code=AccountTracerException.ERR_CODE,
                    ex=id_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        id = cast(int, id_validation.payload)
        
        # --- SEND_THE_WORK_PRODUCT. ---#
        
        trace = AccountTrace(reference=reference, blueprint=fingerprint)
        trace_analysis = AccountTraceAnalysis(id=id, validation_trace=trace)
        return ValidationResult.success(trace_analysis)

    