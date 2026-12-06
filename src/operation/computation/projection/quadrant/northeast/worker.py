# src/operation/computation/projection/quadrant/northeast/worker.py

"""
Module: operation.computation.projection.quadrant.northeast.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import QuadrantStepFunction
from operation import QuadrantProjector
from request import NortheastQuadrantProjectionRequest


class NortheastQuadrantProjector(QuadrantProjector[NortheastQuadrantProjectionRequest]):
    """
    Role:
        -   Computation

    Responsibilities:
        1.  Get the next vector, V, after U in Quadrant Space, using the linear functions:
                - V.x = U.x + x_step
                - V.y = (2 * slope * U.y) + slope

    Attributes:
        slope: int
        x_step: int

    Provides:
        def execute(request: quadrantProjectionRequest) -> ComputationResult

    Super Class:
        QuadrantProjector
    """

    
    def __init__(
            self,
            slope: int = QuadrantStepFunction.NORTHEAST.slope,
            x_step: int = QuadrantStepFunction.NORTHEAST.x_step,
    ):
        """
        Args:
            slope: int
            x_step: int
        """
        super().__init__(slope=slope, x_step=x_step)