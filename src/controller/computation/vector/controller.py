# src/controller/computation/vector/controller.py

"""
Module: controller.computation.vector.controller
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional

from controller import ComputationController
from microservice import (
    EuclideanDistanceMicroservice, ScalarProductMicroservice, VectorAdditionMicroservice
)

class VectorComputationController(ComputationController):
    _addition: VectorAdditionMicroservice
    _euclidean: EuclideanDistanceMicroservice
    _product: ScalarProductMicroservice
    
    def __init__(
            self,
            addition: Optional[VectorAdditionMicroservice] | None = None,
            euclidean: Optional[EuclideanDistanceMicroservice] | None = None,
            product: Optional[ScalarProductMicroservice] | None = None,
        ):
        """
        Args:
            addition: Optional[VectorAdditionMicroservice]
            euclidean: Optional[EuclideanDistanceMicroservice]
            product: Optional[ScalarProductMicroservice]
        """
        self._addition = addition or VectorAdditionMicroservice()
        self._euclidean = euclidean or EuclideanDistanceMicroservice()
        self._product = product or ScalarProductMicroservice()
        
    @property
    def addition(self) -> VectorAdditionMicroservice:
        return self._addition
    
    @property
    def euclidean(self) -> EuclideanDistanceMicroservice:
        return self._euclidean
    
    @property
    def product(self) -> ScalarProductMicroservice:
        return self._product
        