# src/microservice/validation/struct/node/vector/microservice.py

"""
Module: microservice.validation.struct.node.vector.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import VectorNode, VectorNodeBlueprint
from microservice import NodeValidationService
from production import VectorNodeBlueprintExtractor, VectorNodeExtractor
from request import VectorNodeValidationRequest
from util import LoggingLevelRouter


class VectorNodeValidationService(
    NodeValidationService[
        VectorNode
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe VectorNode or VectorNodeBlueprint which can be used directly.

    Attributes:
        concrete_extractor: VectorNodeExtractor
        blueprint_extractor: VectorNodeBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: VectorNodeValidationRequest
            ) -> ValidationResult[VectorNode]
            
        -   def extract_blueprint(
                    request: VectorNodeValidationRequest
            ) -> ValidationResult[VectorNodeBlueprint]

    Super Class:
        NodeValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[VectorNodeExtractor] | None = None,
            blueprint_extractor: Optional[VectorNodeBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[VectorNodeExtractor]
            blueprint_extractor: Optional[VectorNodeBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or VectorNodeExtractor(),
            blueprint_extractor=blueprint_extractor or VectorNodeBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> VectorNodeExtractor:
        return cast(VectorNodeExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> VectorNodeBlueprintExtractor:
        return cast(VectorNodeBlueprintExtractor, super().blueprint_extractor)