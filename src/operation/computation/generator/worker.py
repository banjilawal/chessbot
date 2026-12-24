# src/operation/computation/generator/worker.py

"""
Module: operation.computation.generator.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ComputationResult
from operation import Computer
from request import TopologyRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="TopologyRequest")

class Topology(Computer[TopologyRequest], Generic[T]):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest from a set of SequenceRequests in a Space
            from a common VectorNode.

     Attributes:
     
     Provides:

     Super Class:
        Computer
     """
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        pass