# src/transit/dispatcher/fabrication/search/chain/vector/dispatcher.py

"""
Module: transit.dispatcher.fabrication.search.chain.vector.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, cast

from artifcat import BuildResult
from fabrication import ChainContextBuilder, VectorContextBuilder
from domain import VectorContext
from err import VectorContextBuilderException

from util import LoggingLevelRouter


class VectorContextBuilder(
    ChainContextBuilder[VectorContext]
):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Ensure a VectorContext instance is safe before use.

    Attributes:
        builder: VectorContextChecker

    Provides:
        -   def execute(self, candidate: Any) -> BuildResult[VectorContext]

    Super Class:
        ContextBuilder
    """
    
    def __init__(self, builder: VectorContextBuilder):
        """
        Args:
            builder: VectorContextChecker
        """
        super().__init__(builder=builder)
    
    
    @property
    def worker(self) -> VectorContextBuilder:
        return cast(VectorContextBuilder, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BuildResult[VectorContext]:
        """
        Certify a candidate is a VectorContext that is safe to use.

        Action:
            1.  Send an exception chain in the BuildResult if builder
                returns a failure.
            2.  Otherwise, send the success result.
        Args:
            candidate: Any
        Returns:
            BuildResult[VectorContext]
        Raises:
            VectorContextBuilderException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where builder flags the candidate.
        build = self.builder.execute(candidate=candidate)
        if build.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                VectorContextBuilderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorContextBuilderException.MSG,
                    err_code=VectorContextBuilderException.ERR_CODE,
                    ex=build.exception
                )
            )
        # --- Otherwise, cast and forward the work product to the caller. ---#
        context = cast(VectorContext, build.payload)
        return BuildResult.success(context)

        
    
