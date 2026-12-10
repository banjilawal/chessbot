# src/production/stream/source/context/account/source.py

"""
Module: production.stream.source.context.account.source
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from bootstrap import AccountContextValidationLoader
from domain import AccountContext
from production import AccountContextTrace, AccountTraceAnalysis, ContextSource
from util import LoggingLevelRouter


class AccountSource(ContextSource[AccountContext]):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Runs safety checks on Account super class, then send a 
            RootAccountValidation for additional processing.

    Attributes:
        loader: AccountLoader

    Provides:
        -   def execute(item: Any) -> ValidationResult[RootAccountValidation]

    Super Class:
        Source
    """
    
    def __init__(
            self,
            loader: Optional[AccountContextValidationLoader] | None = None
    ):
        """
        Args:
            loader: Optional[AccountLoader]
        """
        super().__init__(loader=loader or AccountContextValidationLoader())
    
    @property
    def loader(self) -> AccountContextValidationLoader:
        return cast(AccountContextValidationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[AccountTraceAnalysis]:
        """
        Assure a item's properties are reference for a Account

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The Loader fails.
                    -   Account, Formation, Deployment, id, or HomeTeam are flagged.
                    -   The position_table_generator fails.
            2.  Otherwise, send a RootAccountValidation in the success result.
        Args:
            candidate: Any
        Returns:
           ValidationResult[RootAccountValidation]
        Raises:
            RootAccountSourceException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case that loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate)
        if bootstrap.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSourceException.MSG,
                    err_code=AccountSourceException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Get the Trace and Blueprint for additional processing. ---#
        extract = cast(AccountContextTrace, bootstrap.payload)
        reference = extract.reference
        blueprint = reference.extract_blueprint()
        
        # Handle the case that the blueprint is null
        if blueprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSourceException.MSG,
                    err_code=AccountSourceException.ERR_CODE,
                    ex=AccountCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountCarrierEmptyException.MSG,
                        err_code=AccountCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # --- PROCESS_THE_ID_ATTRIBUTE. ---#
        id_validation = self.loader.toolkit.blueprint_id_extractor.execute(
            candidate=blueprint,
            blueprint_owner_name=blueprint.domain_class_name,
            blueprint_type=self.loader.toolkit.types.blueprint,
            blueprint_null_exception=self.loader.toolkit.nulls.blueprint,
        )
        # Handle the case that any id in the blueprint is flagged.
        if id_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSourceException.MSG,
                    err_code=AccountSourceException.ERR_CODE,
                    ex=id_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        id = cast(int, id_validation.payload)
        
        # --- SEND_THE_WORK_PRODUCT. ---#
        validation = AccountTraceAnalysis(
            id=id,
            validation_trace=extract,
        )
        return ValidationResult.success(validation)

    