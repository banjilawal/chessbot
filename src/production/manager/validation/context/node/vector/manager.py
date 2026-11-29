# src/assurance/validator/context/node/vector/validator.py

"""
Module: assurance.validator.context.node.vector.validator
Author: Banji Lawal
Created: 2026-04-03
version: 1.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from bootstrap import VectorNodeContextValidationLoader
from domain import VectorNodeContext
from production import ContextValidationManager
from transit import VectorNodeContextCarrier, VectorNodeContextValidationRouter
from util import LoggingLevelRouter


class VectorNodeNodeContextValidationManager(
    ContextValidationManager[VectorNodeContext]
):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure a VectorNodeContextCarrier and its payload are
            safe to use.

    Attributes:
        loader: VectorNodeContextValidationLoader
        router: VectorNodeContextValidationRouter

    Provides:
        -   def execute(item: Any) -> ValidationResult[VectorNodeContextCarrier]:

    Super Class:
        ContextValidator
    """
    
    def __init__(
            self,
            loader: Optional[VectorNodeContextValidationLoader] | None = None,
            router: Optional[VectorNodeContextValidationRouter] | None = None,
    ):
        """
        Args:
           loader: Optional[VectorNodeContextValidationLoader]
           router: Optional[VectorNodeContextValidationRouter]
        """
        super().__init__(
            loader=loader or VectorNodeContextValidationLoader(),
            router=router or VectorNodeContextValidationRouter(),
        )
    
    @property
    def loader(self) -> VectorNodeContextValidationLoader:
        return cast(VectorNodeContextValidationLoader, super().loader)
    
    @property
    def router(self) -> VectorNodeContextValidationRouter:
        return cast(VectorNodeContextValidationRouter, super().router)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[VectorNodeContextCarrier]:
        """
        Assure a candidate is a safe VectorNodeContextCarrier.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The loader cannot bootstrap the process.
                    -   The chosen context is flagged.
                    -   There is no route to validate the choice.
            2.  Otherwise, send an VectorNodeContextCarrier in the success result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[VectorNodeContextCarrier]
        Raises:
            VectorNodeContextValidatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        result = self.router.execute(candidate)
        if result.is_failure:
            return ValidationResult.failure(
                VectorNodeContextValidationManagerException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeValidationManagerException.MSG,
                    err_code=VectorNodeValidationManagerException.ERR_CODE,
                    ex=result.exception,
                )
            )
        carrier = cast(VectorNodeContextCarrier, result.payload)
        return ValidationResult.success(carrier)




    