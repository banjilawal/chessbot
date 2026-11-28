# src/assurance/depend/service/struct/node/depend.py

"""
Module: assurance.depend.service.struct.node.depend
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""


from __future__ import annotations

from typing import Optional

from assurance import NodeServiceDependency
from domain import VectorNode
from microservice import VectorValidationService


class VectorNodeDependency(NodeServiceDependency[VectorNode]):
    """
    Role:
        - Toolkit

    Responsibilities:
        1.  Bundles validatorClients a Node needs for its primitive and
            upstream relational partners attributes.

    Attributes:
        vector: VectorValidationService

    Provides:

    Super Class:
        NodeDependency
    """
    _vector: VectorValidationService
    
    def __init__(
            self,
            vector: Optional[VectorValidationService] | None = None,
    ):
        """
        Args:
            vector: Optional[VectorValidationService]
        """
        super().__init__()
        self._vector = vector or VectorValidationService()
        
    @property
    def vector(self) -> VectorValidationService:
        return self._vector