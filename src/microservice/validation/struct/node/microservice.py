# src/microservice/validation/node/microservice.py

"""
Module: microservice.validation.node.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ValidationResult
from domain import Node, NodeBlueprint
from microservice import StructValidationService
from production import NodeBlueprintExtractor, NodeExtractor
from request import NodeValidationRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="Node")

class NodeValidationService(
    StructValidationService[T], ABC, Generic[T]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Node or NodeBlueprint which can be used directly.

    Attributes:
        concrete_extractor: NodeExtractor[T]
        blueprint_extractor: NodeBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: NodeValidationRequest[T]
            ) -> ValidationResult[T]
            
        -   def extract_blueprint(
                    request: NodeValidationRequest[T]
            ) -> ValidationResult[NodeBlueprint[T]]

    Super Class:
        NodeValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: NodeExtractor[T],
            blueprint_extractor: NodeBlueprintExtractor
    ):
        """
        Args:
            concrete_extractor: NodeExtractor[T]
            blueprint_extractor: NodeBlueprintExtractor
        """
        super().__init__(
            concrete_extractor=concrete_extractor,
            blueprint_extractor=blueprint_extractor,
        )
        
    @property
    def concrete_extractor(self) -> NodeExtractor[T]:
        return super().concrete_extractor

    @property
    def blueprint_extractor(self) -> NodeBlueprintExtractor:
        return super().blueprint_extractor

    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_concrete_item(self, request: NodeValidationRequest[T]) -> ValidationResult[T]:
        pass
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_blueprint(self, request: NodeValidationRequest[T]) -> ValidationResult[NodeBlueprint[T]]:
        pass