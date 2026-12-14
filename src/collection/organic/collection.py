# src/collection/organic/collection.py

"""
Module: collection.organic.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import abstractmethod
from typing import Generic, Iterator, TypeVar

from collection import DataStruct

T = TypeVar("T")

class OrganicDataStruct(DataStruct[T], Generic[T]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Interface for defining data structures for domain objects.

    Attributes:
        iterator: Iterator[T]

    Provides:

    Super Class:
        DataStruct[T]
    """

    def __init__(self):
        super().__init__()
    
    @property
    @abstractmethod
    def iterator(self) -> Iterator[T]:
        pass