# src/production/stream/endpoint/validation/context/model/account/lastname/inspector.py

"""
Module: production.stream.endpoint.validation.context.model.account.lastname.inspector
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, List, cast

from artifcat import ValidationResult
from domain import AccountContext, AccountContextBlueprint, AccountContextConsumable
from err import NameNullException
from production import AccountContextInspector
from transit import AccountContextCarrier
from util import LoggingLevelRouter

class AccountLastnameContextInspector(AccountContextInspector[str]):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Ensure an AccountContextCarrier with a lastname payload is safe to use.
        
    Attributes:
        toolkit: AccountLayerToolkit

    Provides:
        -   def execute(
                    candidate: Any,
                    validation_trace: AccountContextConsumable,
            ) -> ValidationResult[AccountContextCarrier]

    Super Class:
        AccountContextInspector
    """
    def __init__(self):
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            candidate: Any,
            validation_trace: AccountContextConsumable,
    ) -> ValidationResult[AccountContextCarrier]:
        """
        Assure a candidate is a safe Account-lastname-Context to use or build.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The validation_trace is faulty.
                    -   The blueprint.lastname attribute is null
                    -   Either candidate or blueprint.lastname is flagged.
                    -   THe candidate and blueprint.lastname do not match.
            2.  Otherwise, encapsulate the requested product in the success result.
        Args:
            candidate: Any
            validation_trace: AccountContextConsumable
        Returns:
            ValidationResult[AccountContextCarrier]
        Raises:
            AccountLastnameContextInspectorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get the Consumable and Blueprint for additional processing. ---#
        fingerprint = validation_trace.reference.extract_blueprint()
        
        # Handle the case where a blueprint cannot be created.
        if fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountLastnameContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountLastnameContextInspectorException.MSG,
                    err_code=AccountLastnameContextInspectorException.ERR_CODE,
                    ex=AccountContextCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountContextCarrierEmptyException.MSG,
                        err_code=AccountContextCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # Handle the case where the lastname attribute is not set.
        if fingerprint.lastname is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountLastnameContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountLastnameContextInspectorException.MSG,
                    err_code=AccountLastnameContextInspectorException.ERR_CODE,
                    ex=NameNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=NameNullException.MSG,
                        err_code=NameNullException.ERR_CODE,
                    )
                )
            )
        # --- Process corresponding blueprint and candidate attributes. --#
        safe_values: List[str] = []
        for item in [candidate, fingerprint.lastname]:
            # Handle the case where an item is not a string
            validation = self.toolkit.identity_service.validate_name(item)
            if validation.is_failure:
                # Send the exception chain on failure.
                return ValidationResult.failure(
                    AccountLastnameContextInspectorException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountLastnameContextInspectorException.MSG,
                        err_code=AccountLastnameContextInspectorException.ERR_CODE,
                        ex=validation.exception,
                    )
                )
            safe_values.append = cast(str, validation.payload)
        # Handle the case where candidate does not match the blueprint attribute
        if safe_values[0] == safe_values[1]:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountLastnameContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountLastnameContextInspectorException.MSG,
                    err_code=AccountLastnameContextInspectorException.ERR_CODE,
                    ex=AccountContextConsistencyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountContextConsistencyExceptionn.MSG,
                        err_code=AccountContextConsistencyException.ERR_CODE,
                    )
                )
            )
        # --- Extract the validation payload. ---#
        lastname = safe_values[0]
        
        # --- Forward the appropriate work product to the caller. ---#
        
        # The client wants a safe AccountContext.
        if validation_trace.recipient_wants_concrete:
            model = AccountContext(lastname=lastname)
            payload = AccountContextCarrier(model=model)
            return ValidationResult.success(payload)
        
        # Otherwise, the client is an AccountContextBuilder that needs a Blueprint.
        blueprint = AccountContextBlueprint(lastname=lastname)
        blueprint.mark_as_validated()
        payload = AccountContextCarrier(blueprint=blueprint)
        return ValidationResult.success(payload)
