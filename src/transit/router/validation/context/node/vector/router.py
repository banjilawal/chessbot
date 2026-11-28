# src/transit/route/validation/context/vector/router.py

"""
Module: transit.route.validation.context.vector.router
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from bootstrap import VectorNodeContextValidationLoader
from domain import VectorNodeContext, VectorNodeContextPrimeExtract
from err import MissingValidationRouteException
from production import (
    VectorNodeVectorContextInspector, VectorNodeXContextInspector,
    VectorNodeYContextInspector,
)
from transit import VectorNodeContextCarrier, ContextValidationRouter
from util import LoggingLevelRouter

class VectorNodeContextValidationRouter(
    ContextValidationRouter[VectorNodeContext]
):
    """
    Role
        -   Execution Routing
        
    Responsibilities:
        1.  Routes a ContextPrimeExtract to the right attribute validator.

    Attributes:
        x_inspector: VectorNodeXContextInspector
        y_inspector: VectorNodeYContextInspector
        vector_inspector: VectorNodeVectorContextInspector
        
    Provides:

    Super Class:
        ContextValidationRouter
    """
    _loader: VectorNodeContextValidationLoader
    _x_inspector: VectorNodeXContextInspector
    _y_inspector: VectorNodeYContextInspector
    _vector_inspector: VectorNodeVectorContextInspector
    
    def __init__(
            self,
            loader: Optional[VectorNodeContextValidationLoader] | None = None,
            x_inspector: Optional[VectorNodeXContextInspector] | None = None,
            y_inspector: Optional[VectorNodeYContextInspector] | None = None,
            vector_inspector: Optional[VectorNodeVectorContextInspector] | None = None,
    ):
        """
        Args:
            id_inspector: Optional[VectorIdContextInspector]
            x_inspector: Optional[VectorNodeXContextInspector]
            y_inspector: Optional[VectorNodeYContextInspector]
            vector_inspector: Optional[VectorNodeVectorContextInspector]
        """
        super().__init__(loader=loader or VectorNodeContextValidationLoader())
        self._x_inspector = x_inspector or VectorNodeXContextInspector()
        self._y_inspector = y_inspector or VectorNodeYContextInspector()
        self._vector_inspector = vector_inspector or VectorNodeVectorContextInspector()
    
    @property
    def loader(self) -> VectorNodeContextValidationLoader:
        return cast(VectorNodeContextValidationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[VectorNodeContextCarrier]:
        """
        
        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The loader cannot bootstrap the process.
                    -   The context value raises an error.
                    -   No validation route exists for the attribute.
            2.  Otherwise, send an VectorNodeContextCarrier in the success result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[VectorNodeContextCarrier]
        Raises:
            VectorNodeContextValidationRouterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        bootstrap = self.loader.execute(bootstrap=candidate)
        if bootstrap.is_failure:
            return ValidationResult.failure(
                VectorNodeContextValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeContextValidationRouterException.MSG,
                    err_code=VectorNodeContextValidationRouterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        prime_extract = cast(VectorNodeContextPrimeExtract, bootstrap.payload)
        fingerprint = prime_extract.reference.extract_blueprint()
        
        if fingerprint is None:
            return ValidationResult.failure(
                VectorNodeContextValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeContextValidationRouterException.MSG,
                    err_code=VectorNodeContextValidationRouterException.ERR_CODE,
                    ex=VectorNodeContextCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeContextCarrierEmptyException.MSG,
                        err_code=VectorNodeContextCarrierEmptyException.ERR_CODE,
                    ),
                )
            )
        result = ValidationResult.failure(MissingValidationRouteException())

        if fingerprint.x is not None:
            result = self._x_inspector.execute(
                candidate=fingerprint.x,
                prime_extract=prime_extract,
            )
        if fingerprint.y is not None:
            result = self._y_inspector.execute(
                candidate=fingerprint.y,
                prime_extract=prime_extract,
            )
        if fingerprint.vector is not None:
            result = self._vector_inspector.execute(
                candidate=fingerprint.vector,
                prime_extract=prime_extract,
            )
        if result.is_failure:
            return ValidationResult.failure(
                VectorNodeContextValidationRouterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeContextValidationRouterException.MSG,
                    err_code=VectorNodeContextValidationRouterException.ERR_CODE,
                    ex=result.exception,
                )
            )
        carrier = cast(VectorNodeContextCarrier, result.payload)
        return ValidationResult.success(carrier)
        
        
        
        