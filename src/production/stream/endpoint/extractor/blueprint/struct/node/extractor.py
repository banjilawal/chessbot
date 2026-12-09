# src/production/stream/endpoint/extractor/blueprint/struct/node/extractor.py

"""
Module: production.stream.endpoint.extractor.blueprint.struct.node.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from domain import Node
from production import StructBlueprintExtractor
from transit import ValidationDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="Node")

class NodeBlueprintExtractor(StructBlueprintExtractor[T], ABC, Generic[T]):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe NodeBlueprint which a NodeBuilder can use.

    Attributes:
        dispatcher: ValidationDispatcher[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[T]

    Super Class:
        StructBlueprintExtractor
    """
    
    def __init__(self, dispatcher: ValidationDispatcher[T]):
        super().__init__(dispatcher=dispatcher)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[T]:
        """
        Deliver a safe NodeBlueprint which a NodeBuilder can use.

        Args:
            candidate: Any
        Result:
            ValidationResult[T]
        Raises:
            NodeBlueprintExtractorException
        """
        pass
    