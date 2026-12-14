# src/repo/repo.py

"""
Module: repo.repo
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from collection import DataStruct
from microservice import InsertionMicroservice, SearchMicroservice

T = TypeVar("T")

class Repo(ABC, Generic[T]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Wrapper for DataStructs which provides Insertion and Search services.

    Attributes:
        data: T
        searcher: SearchMicroservice,
        inserter: InsertionMicroservice

    Provides:

    Super Class:
    """
    _data_struct: DataStruct[T]
    _searcher: SearchMicroservice
    _inserter: InsertionMicroservice
    
    def __init__(
            self,
            data_struct: DataStruct[T],
            searcher: SearchMicroservice,
            inserter: InsertionMicroservice,
    ):
        """
        Args:
            data_struct: DataStruct[T]
            searcher: SearchMicroservice,
            inserter: InsertionMicroservice
        """
        self._data_struct = data_struct
        self._searcher = searcher
        self._inserter = inserter
        
    @property
    def data_struct(self) -> DataStruct[T]:
        return self._data_struct
    
    @property
    def searcher(self) -> SearchMicroservice:
        return self._searcher
    
    @property
    def inserter(self) -> InsertionMicroservice:
        return self._inserter
    