# src/operation/computation/projection/axis/west/worker.py

"""
Module: operation.computation.projection.axis.west.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import AxisDelta, Vector
from operation import AxisProjector
from request import WestAxisProjectionRequest


class WestAxisProjector(AxisProjector[WestAxisProjectionRequest]):
    """
    Role:
        -   Computation

    Responsibilities:
        1.  Get the next vector, V, after U in Axis Space, by addition of a delta_vector
                - V.x = U.x + delta.x
                - V.y = U.x + delta.y

    Attributes:
        delta: Vector

    Provides:
        def execute(request: AxisProjectionRequest) -> ComputationResult

    Super Class:
        AxisStepper
    """
    
    def __init__(self, delta: Vector = AxisDelta.WEST.vector):
        """
        Args:
            delta: Vector
        """
        super().__init__(delta=delta)
