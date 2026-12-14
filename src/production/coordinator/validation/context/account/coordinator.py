# src/production/coordinator/validation/context/account/coordinator.py

"""
Module: production.coordinator.validation.context.account.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from domain import AccountContext


class AccountContextValidationCoordinator(
    ContextValidationCoordinator[
        AccountContext
    ]
):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure an AccountContextCarrier and its payload are
            safe to use.

    Attributes:
        source: AccountContextValidationSource
        router: AccountContextValidationRouter

    Provides:
        -   def execute(item: Any) -> ValidationResult[AccountContextCarrier]:

    Super Class:
        ContextValidator
    """
    
    def __init__(
            self,
            source: Optional[AccountContextValidationSource] | None = None,
            router: Optional[AccountContextValidationRouter] | None = None,
    ):
        """
        Args:
           source: Optional[AccountContextValidationSource]
           router: Optional[AccountContextValidationRouter]
        """
        super().__init__(
            source=source or AccountContextValidationSource(),
            router=router or AccountContextValidationRouter(),
        )
    
    @property
    def source(self) -> AccountContextValidationSource:
        return cast(AccountContextValidationSource, super().source)
    
    @property
    def router(self) -> AccountContextValidationRouter:
        return cast(AccountContextValidationRouter, super().router)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[AccountContextCarrier]:
        """
        Assure a candidate is a safe AccountContextCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The source cannot bootstrap the process.
                    -   The chosen context is flagged.
                    -   There is no route to validate the choice.
            2.  Otherwise, send an AccountContextCarrier in the success result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[AccountContextCarrier]
        Raises:
            AccountContextValidatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        result = self._router.execute(candidate)
        if result.is_failure:
            return ValidationResult.failure(
                AccountContextValidationCoordinatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountValidationCoordinatorException.MSG,
                    err_code=AccountValidationCoordinatorException.ERR_CODE,
                    ex=result.exception,
                )
            )
        carrier = cast(AccountContextCarrier, result.authorization_applicant)
        return ValidationResult.success(carrier)




    