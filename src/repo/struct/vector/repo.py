# src/repo/struct/vector/repo.py

"""
Module: repo.struct.vector.repo
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from collection import VectorNodeChain
from domain import VectorNode
from microservice import (
    VectorNodeChainTrimMicroservice, VectorNodeDeletionMicroservice, VectorNodeInsertionMicroservice,
    VectorNodeSearchMicroservice
)
from repo import NodeRepo


class VectorRepo(NodeRepo[VectorNode]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  VectorNodeChain wrapper which provides Insertion and Search services.

    Attributes:
        data: VectorNodeChain
        searcher: VectorNodeSearchMicroservice
        inserter: VectorNodeInsertionMicroservice
        trimmer: VectorNodeChainTrimMicroservice
        deleter: VectorNodeDeletionMicroservice
        
    Provides:

    Super Class:
        NodeRepo
    """
    
    def __init__(
            self,
            data_struct: Optional[VectorNodeChain] | None = None,
            searcher: Optional[VectorNodeSearchMicroservice] | None = None,
            inserter: Optional[VectorNodeInsertionMicroservice] | None = None,
            trimmer: Optional[VectorNodeChainTrimMicroservice] | None = None,
            deleter: Optional[VectorNodeDeletionMicroservice] | None = None,
    ):
        """
        Args:
            data_struct: Optional[VectorNodeChain]
            searcher: Optional[VectorNodeSearchMicroservice]
            inserter: Optional[VectorNodeInsertionMicroservice]
            trimmer: Optional[VectorNodeChainTrimMicroservice]
            deleter: Optional[VectorNodeDeletionMicroservice]
        """
        super().__init__(
            data_struct=data_struct or VectorNodeChain(),
            searcher=searcher or VectorNodeSearchMicroservice(),
            inserter=inserter or VectorNodeInsertionMicroservice(),
            trimmer=trimmer or VectorNodeChainTrimMicroservice(),
            deleter=deleter or VectorNodeDeletionMicroservice(),
        )
        
    @property
    def data_struct(self) -> VectorNodeChain:
        return cast(VectorNodeChain, super().data_struct)
    
    @property
    def searcher(self) -> VectorNodeSearchMicroservice:
        return cast(VectorNodeSearchMicroservice, super().searcher)
    
    @property
    def inserter(self) -> VectorNodeInsertionMicroservice:
        return cast(VectorNodeInsertionMicroservice, super().inserter)
    
    @property
    def trimmer(self) -> VectorNodeChainTrimMicroservice:
        return cast(VectorNodeChainTrimMicroservice, super().trimmer)
    
    @property
    def deleter(self) -> VectorNodeDeletionMicroservice:
        return cast(VectorNodeDeletionMicroservice, super().deleter)
    