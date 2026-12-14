# src/trace/validation/model/alert/trace.py

"""
Module: trace.validation.model.alert.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Alert, AlertBlueprint
from trace import ModelValidationTrace
from transit import AlertCarrier


class AlertTrace(ModelValidationTrace[Alert]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for AlertValidator.

    Attributes:
        carrier: AlertCarrier
        blueprint: Optional[AlertBlueprint]

    Provides:

    Super Class:
        ModelValidationTrace
    """

    def __init__(
            self,
            reference: AlertCarrier,
            blueprint: Optional[AlertBlueprint] | None = None,
    ):
        """
        Args:
            reference: AlertCarrier
            blueprint: Optional[Blueprint[Alert]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> AlertCarrier:
        return cast(AlertCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[AlertBlueprint]:
        return cast(AlertBlueprint, super().blueprint)