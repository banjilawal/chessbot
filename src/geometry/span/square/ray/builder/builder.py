# src/geometry/span/square/ray/build/exception.py

"""
Module: geometry.span.square.ray.build.build
Author: Banji Lawal
Created: 2026-03-11
version: 1.0.0
"""

from __future__ import annotations

from typing import List

from domain.model import Coord
from math.span import CoordRay, SquareRay, SquareRayBuilderException
from geometry.square import Square, SquareContext, SquareNotFoundException, SquareStackService
from system import Builder, BuildResult, LoggingLevelRouter, SearchResult


class SquareRayBuilder(Builder[SquareRay]):
    
    @classmethod
    @LoggingLevelRouter.monitor
    def build(
            cls,
            coord_ray: CoordRay,
            square_stack: SquareStackService,
    ) -> BuildResult[SquareRay]:
        """
        Map a CoordRay to a SquareRay
        Args:
            coord_ray: CoordRay
            square_stack: SquareStackService
            
        Returns:
            BuildResult[SquareRay]
        
        Raises:
              SquareRayBuilderException
        """
        method = f"{cls.__class__.__name__}.build"
        
        # --- Find square which maps to the ray's origin. ---#
        origin_member_square_search_result = cls._search_square_by_coord(
            coord=coord_ray.origin,
            square_stack=square_stack
        )
        # Handle the case where the search does not succeed.
        if origin_member_square_search_result.is_failure:
            # Send the exception chain on failure.
            SearchResult.failure(
                SquareRayBuilderException(
                    cls_mthd=method,
                    op=SquareRayBuilderException.OP,
                    msg=SquareRayBuilderException.MSG,
                    err_code=SquareRayBuilderException.ERR_CODE,
                    mthd_rslt_type=SquareRayBuilderException.MTHD_RSLT,
                    ex=origin_member_square_search_result.exception,
                )
            )
        # --- Use the origin_square search result to initialize the SquareRay. ---#
        square_ray = SquareRay(origin=origin_member_square_search_result.authorization_applicant[0])
        
        # --- Map the coord_ray's points to squares. ---#
        for coord in coord_ray.items:
            member_square_search_result = square_stack.execute(context=SquareContext(coord))
            
            # Handle the case where the search does not succeed.
            if member_square_search_result.is_failure:
                # Send the exception chain on failure.
                SearchResult.failure(
                    SquareRayBuilderException(
                        cls_mthd=method,
                        op=SquareRayBuilderException.OP,
                        msg=SquareRayBuilderException.MSG,
                        err_code=SquareRayBuilderException.ERR_CODE,
                        mthd_rslt_type=SquareRayBuilderException.MTHD_RSLT,
                        ex=member_square_search_result.exception,
                    )
                )
             # --- Append the found square into ray's members ---#
            if member_square_search_result.authorization_applicant[0] not in square_ray.items:
                square_ray.items.append(member_square_search_result.authorization_applicant[0])
    
        # --- Send the built ray to the caller. ---#
        return BuildResult.success(square_ray)
        
    @classmethod
    @LoggingLevelRouter.monitor
    def _search_square_by_coord(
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
            SquareRayBuilderException
        """
        method = f"{cls.__class__.__name__}._search_square_by_coord"
        
        search_result = square_stack.execute(context=SquareContext(coord=coord))
        # Handle the case where the context is not completed.
        if search_result.is_failure:
            # Send the exception chain on failure.
            SearchResult.failure(
                SquareRayBuilderException(
                    cls_mthd=method,
                    op=SquareRayBuilderException.OP,
                    msg=SquareRayBuilderException.MSG,
                    err_code=SquareRayBuilderException.ERR_CODE,
                    mthd_rslt_type=SquareRayBuilderException.MTHD_RSLT,
                    ex=search_result.exception,
                )
            )
        # Handle the case where a square is not found.
        if search_result.no_recurrences_exist:
            # Send the exception chain on failure.
            SearchResult.failure(
                SquareRayBuilderException(
                    cls_mthd=method,
                    op=SquareRayBuilderException.OP,
                    msg=SquareRayBuilderException.MSG,
                    err_code=SquareRayBuilderException.ERR_CODE,
                    mthd_rslt_type=SquareRayBuilderException.MTHD_RSLT,
                    ex=SquareNotFoundException(
                        var="coord",
                        val=f"{coord}",
                        msg=SquareRayBuilderException.MSG,
                        err_code=SquareRayBuilderException.ERR_CODE,
                    )
                )
            )
        # --- Return the search success result. ---#
        return search_result