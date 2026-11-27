# src/domain/bluprint/context/node/vectorNode/blueprint.py

"""
Module: domain.bluprint.context.node.vectorNode.blueprint
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, Optional, Type, cast

from domain import ContextBlueprint, Vector, VectorNodeContext
from err import VectorNodeContextNullException


class VectorNodeContextBlueprint(ContextBlueprint[VectorNodeContext]):
    """
     Role:
        1.  Metadata

     Responsibilities:
         1.  Provide attributes for hydrating an VectorNodeContext.
         
     Attributes:
        domain_class: Type[VectorNodeContext]
        domain_null_exception: VectorNodeContextNullException
        x: Optional[int]
        y: Optional[int]
        player: Optional[Player]
        color: Optional[XColor]

     Provides:

     Super Class:
        ContextBlueprint
     """

    _x: Optional[int]
    _y: Optional[int]
    _vector: Optional[Vector]
    
    def __init__(
            self,
            domain_class: Optional[Type[VectorNodeContext]] | None = None,
            domain_null_exception: Optional[VectorNodeContextNullException] | None = None,
            x: Optional[int] | None = None,
            y: Optional[int] | None = None,
            vector: Optional[Vector] | None = None,
    ):
        """
        Args:
            domain_class: Type[VectorNodeContext]
            domain_null_exception: VectorNodeContextNullException
            x: Optional[int]
            y: Optional[int]
            vector: Optional[Vector]
        """
        super().__init__(
            domain_class=domain_class or Type[VectorNodeContext],
            domain_null_exception=domain_null_exception or VectorNodeContextNullException(),
        )
        self._x = x
        self._y = y
        self._vector = vector
    
    @property
    def domain_class(self) -> Type[VectorNodeContext]:
        return cast(Type[VectorNodeContext], super().domain_class)
    
    @property
    def domain_null_exception(self) -> VectorNodeContextNullException:
        return  cast(VectorNodeContextNullException, super().domain_null_exception)
    
    @property
    def x(self) -> Optional[int]:
        return self._x
    
    @property
    def y(self) -> Optional[int]:
        return self._y
    
    @property
    def vector(self) -> Optional[Vector]:
        return self._vector
    
    @property
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "x": self._x,
            "y": self._y,
            "model": self._vector
        }
    
    
    
    
    


