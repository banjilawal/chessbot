# src/geometry/span/square/span/build/exception.py

"""
Module: geometry.span.square.span.build.build
Author: Banji Lawal
Created: 2026-03-11
version: 1.0.0
"""

from __future__ import annotations

from typing import List

from domain.model import Coord
from math.span.square import SquareSpanBuilderException
from geometry.square import Square, SquareContext, SquareStackService
from math.span import CoordRay, CoordSpan, SquareRay, SquareSpan
from system import BuildResult, Builder, ComputationResult, LoggingLevelRouter, SearchResult


class SquareSpanBuilder(Builder[SquareSpan]):
    
    @classmethod
    @LoggingLevelRouter.monitor
    def build(cls, coord_span: CoordSpan, square_stack: SquareStackService) -> BuildResult[SquareSpan]:
        """
        Args:
            coord_span: CoordSpan
            square_stack: SquareStackService
            
        Returns:
            BuildResult[SquareSpan]
            
        Raises:
            SquareSpanBuilderException
        """
        method = f"{cls.__class__.__name__}.build"
        
        # --- Find square which maps to the ray's origin. ---#
        square_span_origin_result = cls._square_from_coord(
            coord=coord_span.origin,
            square_stack=square_stack
        )
        # Handle the case where the search does not succeed.
        if square_span_origin_result.is_failure:
            # Send the exception chain on failure.
            SearchResult.failure(
                SquareSpanBuilderException(
                    cls_mthd=method,
                    op=SquareSpanBuilderException.OP,
                    msg=SquareSpanBuilderException.MSG,
                    err_code=SquareSpanBuilderException.ERR_CODE,
                    mthd_rslt_type=SquareSpanBuilderException.MTHD_RSLT,
                    ex=square_span_origin_result.exception,
                )
            )
        # --- Hand off the SquareSpan production to the helper. ---#
        return cls._square_span_build_helper(
            coord_span=coord_span,
            square_stack=square_stack,
            origin_square=square_span_origin_result.authorization_applicant[0]
        )

    @classmethod
    @LoggingLevelRouter.monitor
    def _square_span_build_helper(
            cls,
            coord_span: CoordSpan,
            origin_square: Square,
            square_stack: SquareStackService
    ) -> BuildResult[SquareSpan]:
        """
        Args:
            origin_square: Square
            coord_span: CoordSpan
            square_stack: SquareStackService
            
        Returns:
            BuildResult[SquareSpan]
            
        Raises:
            SquareSpanBuilderException
        """
        method = f"{cls.__class__.__name__}.square_span_build_helper"
        
        # --- Use the origin_square search result to initialize the SquareRay. ---#
        square_span = SquareSpan(origin=origin_square, rays=[])
        
        # --- Derive the SquareRays from the CoordRays---#
        for coord_ray in coord_span.rays:
            derivation_result = cls._derive_square_ray(
                coord_ray=coord_ray,
                square_stack=square_stack,
            )
            # Handle the case where the derivation does not produce a result.
            if derivation_result.is_failure:
                # Send the exception chain on failure.
                BuildResult.failure(
                    SquareSpanBuilderException(
                        cls_mthd=method,
                        op=SquareSpanBuilderException.OP,
                        msg=SquareSpanBuilderException.MSG,
                        err_code=SquareSpanBuilderException.ERR_CODE,
                        mthd_rslt_type=SquareSpanBuilderException.MTHD_RSLT,
                        ex=derivation_result.exception,
                    )
                )
            # --- Append the ray derivation to its span. ---#
            square_span.rays.append(derivation_result.authorization_applicant)
        
        # --- Send the square_span to the caller. ---#
        return BuildResult.success(square_span)
        
    
    @classmethod
    @LoggingLevelRouter.monitor
    def _derive_square_ray(
            cls,
            coord_ray: CoordRay,
            square_stack: SquareStackService,
    ) -> ComputationResult[SquareRay]:
        """
        Map a CoordRay to a SquareRay
        Args:
            coord_ray: CoordRay
            square_stack: SquareStackService
            
        Returns:
            BuildResult[SquareRay]
        
        Raises:
              SquareSpanBuilderException
        """
        method = f"{cls.__class__.__name__}._derive_square_ray"
        
        # --- Find square which maps to the ray's origin. ---#
        square_ray_origin_result = cls._square_from_coord(
            coord=coord_ray.origin,
            square_stack=square_stack
        )
        # Handle the case where the search does not succeed.
        if square_ray_origin_result.is_failure:
            # Send the exception chain on failure.
            SearchResult.failure(
                SquareSpanBuilderException(
                    cls_mthd=method,
                    op=SquareSpanBuilderException.OP,
                    msg=SquareSpanBuilderException.MSG,
                    err_code=SquareSpanBuilderException.ERR_CODE,
                    mthd_rslt_type=SquareSpanBuilderException.MTHD_RSLT,
                    ex=square_ray_origin_result.exception,
                )
            )
        # --- Use the origin_square search result to initialize the SquareRay. ---#
        square_ray = SquareRay(origin=square_ray_origin_result.authorization_applicant[0], points=[])
        
        # --- Map the coord_ray's points to squares. ---#
        for coord in coord_ray.items:
            square_search_result = cls._square_from_coord(
                coord=coord,
                square_stack=square_stack
            )
            # Handle the case where the search does not succeed.
            if square_search_result.is_failure:
                # Send the exception chain on failure.
                SearchResult.failure(
                    SquareSpanBuilderException(
                        cls_mthd=method,
                        op=SquareSpanBuilderException.OP,
                        msg=SquareSpanBuilderException.MSG,
                        err_code=SquareSpanBuilderException.ERR_CODE,
                        mthd_rslt_type=SquareSpanBuilderException.MTHD_RSLT,
                        ex=square_search_result.exception,
                    )
                )
             # --- Append the found square into ray's members ---#
            if square_search_result.authorization_applicant[0] not in square_ray.items:
                square_ray.items.append(square_search_result.authorization_applicant[0])
    
        # --- Send the built ray to the caller. ---#
        return ComputationResult.success(square_ray)
        
    @classmethod
    @LoggingLevelRouter.monitor
    def _square_from_coord(
            cls,
            coord: Coord,
            square_stack: SquareStackService
    ) -> SearchResult[List[Square]]:
        """
        Find a square at the Coord.
        
        Args:
            coord: Coord
            square_stack: SquareStackService
            
        Returns:
            SearchResult[SquareSpan]
            
        Raises:
            SquareNotFoundException
            SquareSpanBuilderException
        """
        method = f"{cls.__class__.__name__}.square_from_coord"
        
        search_result = square_stack.execute(context=SquareContext(coord=coord))
        # Handle the case where the context is not completed.
        if search_result.is_failure:
            # Send the exception chain on failure.
            SearchResult.failure(
                SquareSpanBuilderException(
                    cls_mthd=method,
                    op=SquareSpanBuilderException.OP,
                    msg=SquareSpanBuilderException.MSG,
                    err_code=SquareSpanBuilderException.ERR_CODE,
                    mthd_rslt_type=SquareSpanBuilderException.MTHD_RSLT,
                    ex=search_result.exception,
                )
            )

        # --- Return the search success result. ---#
        return search_result