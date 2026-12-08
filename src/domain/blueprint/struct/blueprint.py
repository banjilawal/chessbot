# src/domain/bluprint/struct/blueprint.py

"""
Module: domain.bluprint.struct.blueprint
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, Type, TypeVar

from domain import Blueprint, Struct
from err import StructNullException

T = TypeVar("T", bound="Struct")

class StructBlueprint(Blueprint[T], ABC, Generic[T]):
    """
     Role:
        1.  Metadata

     Responsibilities:
         1.  Provide attributes for hydrating a Struct.

     Attributes:
         domain_class: Type[T]
         domain_null_exception: StructNullException

     Provides:

     Super class:
        Blueprint
     """
    
    def __init__(
            self,
            domain_class: Type[T],
            domain_null_exception: Optional[StructNullException]  | None = None,
    ):
        """
        ArgT:
            domain_class: Type[T]
            domain_null_exception: StructNullException
        """
        super().__init__(
            domain_class=domain_class,
            domain_null_exception=domain_null_exception or StructNullException()
        )



    