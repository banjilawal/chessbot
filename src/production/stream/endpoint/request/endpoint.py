# src/production/stream/endpoint/request/endpoint.py

"""
Module: production.stream.endpoint.request.endpoint
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ComputationResult
from request import TraversalTopologyRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="TraversalTopologyRequest")


class SequenceRequestTupler(ABC, Generic[T]):
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        pass