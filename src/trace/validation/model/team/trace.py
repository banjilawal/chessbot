# src/trace/validation/model/team/trace.py

"""
Module: trace.validation.model.team.trace
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Team, TeamBlueprint
from trace import ModelValidationTrace
from transit import TeamCarrier


class TeamTrace(ModelValidationTrace[Team]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist Blueprint and Carrier data for TeamValidator.

    Attributes:
        carrier: TeamCarrier
        blueprint: Optional[TeamBlueprint]

    Provides:

    Super Class:
        ModelValidationTrace
    """

    def __init__(
            self,
            reference: TeamCarrier,
            blueprint: Optional[TeamBlueprint] | None = None,
    ):
        """
        Args:
            reference: TeamCarrier
            blueprint: Optional[Blueprint[Team]]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> TeamCarrier:
        return cast(TeamCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[TeamBlueprint]:
        return cast(TeamBlueprint, super().blueprint)