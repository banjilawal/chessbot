# src/production/stream/trace/validation/model/alert/resource.py

"""
Module: production.stream.trace.validation.model.alert.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Alert, AlertBlueprint
from production import ModelValidationTrace
from transit import AlertCarrier


class AlertConsumable(ModelValidationTrace[Alert]):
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
        ModelConsumable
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