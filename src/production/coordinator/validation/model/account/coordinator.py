# src/production/coordinator/validation/model/account/coordinator.py

"""
Module: production.coordinator.validation.model.account.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from assurance import AccountLayerToolkit
from bootstrap import AccountValidationLoader
from domain import Account
from production import AccountTrace, ModelValidationCoordinator
from transit import AccountCarrier, AccountValidationRouter
from util import LoggingLevelRouter


class AccountValidationCoordinator(
    ModelValidationCoordinator[
        Account
    ]
):
    """
    Role
        - Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure an AccountCarrier is safe to use.

    Attributes:
        router: AccountValidationRouter
        loader: AccountValidationLoader

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[AccountCarrier]:

    Super Class:
        ModelValidationCoordinator
    """
    
    def __init__(
            self,
            router: Optional[AccountValidationRouter] | None = None,
            trace_analyzer: Optional[AccountValidationTraceAnalyzer] | None = None,
    ):
        """
        Args:
            router: Optional[AccountValidationRouter]
             loader: Optional[AccountValidationLoader]
        """
        super().__init__(
            router=router or AccountValidationRouter(),
            loader=loader or AccountValidationLoader(),
        )
    
    @property
    def router(self) -> AccountValidationRouter:
        return cast(AccountValidationRouter, super().router)
    
    @property
    def loader(self) -> AccountValidationLoader:
        return cast(AccountValidationLoader, super().loader)
    
    @property
    def toolkit(self) -> AccountLayerToolkit:
        return  self.loader.toolkit
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[AccountCarrier]:
        """
        Assure a candidate is a safe AccountCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The Router fails.
                    -   Team, Formation, Deployment, id, or HomeAccount are flagged.
                    -   The coordinator does not return a product
            2.  Otherwise, send an AccountCarrier in the success result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[AccountCarrier]
        Raises:
            AccountValidationCoordinatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        bootstrap = self.loader.execute(candidate=candidate)
        if bootstrap.is_failure:
            return ValidationResult.failure(
                AccountValidationCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountValidationCoordinatorException.MSG,
                    err_code=AccountValidationCoordinatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        trace = cast(AccountTrace, bootstrap.payload)
        
        validation = self.router.execute(validation_trace=trace)
        if validation.is_failure:
            return ValidationResult.failure(
                AccountValidationCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountValidationCoordinatorException.MSG,
                    err_code=AccountValidationCoordinatorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        carrier = cast(AccountCarrier, validation.payload)
        return ValidationResult.success(carrier)
    