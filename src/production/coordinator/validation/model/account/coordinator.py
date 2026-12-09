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
from domain import Account
from err import AccountValidatorException
from production import AccountValidationCoordinator, ModelValidationCoordinator
from transit import AccountCarrier, AccountValidation, AccountValidationRouter
from util import LoggingLevelRouter


class AccountValidationCoordinator(
    ModelValidationCoordinator[Account]
):
    """
    Role
        - Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure an AccountCarrier is safe to use.

    Attributes:
        router: Optional[AccountValidationRouter]
        coordinator: Optional[AccountValidationCoordinator]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[AccountCarrier]:

    Super Class:
        ModelValidationCoordinator
    """
    
    def __init__(
            self,
            router: Optional[AccountValidationRouter] | None = None,
            coordinator: Optional[AccountValidationCoordinator] | None = None,
    ):
        """
        Args:
            router: Optional[AccountValidationRouter]
            coordinator: Optional[AccountValidationCoordinator]
        """
        super().__init__(
            router=router or AccountValidationRouter(),
            coordinator=coordinator or AccountValidationCoordinator(),
        )
    
    @property
    def router(self) -> AccountValidationRouter:
        return super().router
    
    @property
    def coordinator(self) -> AccountValidationCoordinator:
        return cast(AccountValidationCoordinator, super().coordinator)
    
    @LoggingLevelRouter.monitor
    def execute(self, item: Any) -> ValidationResult[AccountCarrier]:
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
            item: Any
        Returns:
            ValidationResult[AccountCarrier]
        Raises:
            AccountValidatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        product = self.coordinator.execute(item=item)
        if product.is_failure:
            return ValidationResult.failure(
                AccountValidatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountValidatorException.MSG,
                    err_code=AccountValidatorException.ERR_CODE,
                    ex=product.exception,
                )
            )
        validation = cast(AccountValidation, product.content)
        
        validation = self.router.execute(validation=validation)
        if validation.is_failure:
            return ValidationResult.failure(
                AccountValidatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountValidatorException.MSG,
                    err_code=AccountValidatorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        carrier = cast(AccountCarrier, validation.payload)
        return ValidationResult.success(carrier)
    