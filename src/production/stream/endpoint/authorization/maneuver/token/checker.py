# src/production/stream/endpoint/authorization/maneuver/token/checker.py

"""
Module: production.stream.endpoint.authorization.maneuver.checker
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from artifcat import ManeuverDecision
from authorization import ManeuverApplicantChecker
from domain import Token
from exchange import ManeuverPermissionRequest
from util import LoggingLevelRouter


class ManeuverTokenChecker(ManeuverApplicantChecker[Token], ABC):
    """
    Role:
        -   Authorization

    Responsibilities:
        1.  Interface for checking a Token attribute satisfies Maneuver requirements.

    Attributes:

    Provides:
        -   def execute(request: ManeuverPermissionRequest) -> ManeuverDecision

    Super Class:
        ManeuverApplicantChecker
    """
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: ManeuverPermissionRequest) -> ManeuverDecision:
        """
        Decide if a Token can be granted permission to launch an Maneuver.
        Args:
            request: ManeuverPermissionRequest
        Returns:
           ManeuverDecision
        Raises:
          ManeuverTokenCheckerException
        """
        pass