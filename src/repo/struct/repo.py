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

from collection import NodeChain
from domain import Node
from microservice import ChainTrimMicroservice, DeletionMicroservice, InsertionMicroservice, SearchMicroservice
from repo import Repo

T = TypeVar("T", bound="Node")

class NodeRepo(Repo[T], ABC, Generic[T]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Wrapper for DataStructs which provides Insertion and Search services.

    Attributes:
        trimmer: ChainTrimMicroservice
        deleter: DeletionMicroservice

    Provides:

    Super Class:
        Repo
    """
    _trimmer: ChainTrimMicroservice
    _deleter: DeletionMicroservice
    
    def __init__(
            self,
            data_struct: NodeChain[T],
            searcher: SearchMicroservice,
            inserter: InsertionMicroservice,
            trimmer: ChainTrimMicroservice,
            deleter: DeletionMicroservice,
    ):
        """
        Args:
            data_struct: NodeChain[T]
            searcher: SearchMicroservice
            inserter: InsertionMicroservice
            trimmer: ChainTrimMicroservice
            deleter: DeletionMicroservice
        """
        super().__init__(data_struct=data_struct, searcher=searcher, inserter=inserter)
        self._trimmer = trimmer
        self._deleter = deleter
        
    @property
    def trimmer(self) -> ChainTrimMicroservice:
        return self._trimmer
    
    @property
    def deleter(self) -> DeletionMicroservice:
        return self._deleter
        
        
    