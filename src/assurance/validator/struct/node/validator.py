# src/assurance/validator/struct/node/validator.py

"""
Module: assurance.validator.struct.node.validator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar, cast

from artifcat import ValidationResult
from assurance import NodeValidationLoader, NodeLayerToolkit, StructValidator
from domain import Node
from transit import NodeCarrier
from util import LoggingLevelRouter

T = TypeVar("T", bound="Node")


class NodeValidator(StructValidator[T], ABC, Generic[T]):
    """
    Role
        - Integrity Assurance Worker

    Responsibilities:
        1.  Check that a candidate is the right type of not-null EntityCarrier.
        2.  Run safety checks on structs and blueprints inside an EntityCarrier's payload.

    Attributes:
        loader: NodeLoader[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[StructCarrier[T]]:

    Super Class:
        StructValidator
    """
    
    def __init__(self, loader: NodeValidationLoader[T]):
        """
        Args:
            loader: NodeLayerToolkit[T]
        """
        super().__init__(loader=loader)
    
    @property
    def toolkit(self) -> NodeLayerToolkit[T]:
        return cast(NodeLayerToolkit[T], super().toolkit)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[NodeCarrier[T]]:
        """
        Verify the candidate is an EntityCarrier whose payload is safe.
        Args:
            candidate: Any
        Returns:
           ValidationResult[NodeCarrier[T]]
        Raises:
            NodeValidatorException
        """
        pass
    
    
