# src/production/stream/source/model/square/analyzer.py

"""
Module: production.stream.source.model.square.source
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from assurance import SquareLayerToolkit
from bootstrap import SquareValidationLoader
from domain import Square
from production import ModelModelValidationTracer
from util import LoggingLevelRouter


class SquareModelValidationTracer(ModelModelValidationTracer[Square]):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Runs safety checks on Square super class, then send a RootSquareValidation
            for additional processing.

    Attributes:
        loader: SquareLoader

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[RootSquareValidation]

    Super Class:
        ValidationSource
    """
    
    def __init__(
            self,
            loader: Optional[SquareValidationLoader] | None = None
    ):
        """
        Args:
            loader: Optional[SquareLoader]
        """
        super().__init__(loader=loader or SquareValidationLoader())
        
    @property
    def loader(self) -> SquareValidationLoader:
        return cast(SquareValidationLoader, super().loader)
    
    @property
    def toolkit(self) -> SquareLayerToolkit:
        return self.loader.toolkit
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[RootSquareValidation]:
        """
        Assure a candidate's properties are reference for a Square

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The Loader fails.
                    -   Coord, Name, State, id, HomeSquare or Board are flagged.
            2.  Otherwise, send a SquareProductValidation in the success result.
        Args:
            candidate: Any
        Returns:
           ValidationResult[SquareProductValidation]
        Raises:
            SquareValidationSourceException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate)
        if bootstrap.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationSourceException.MSG,
                    err_code=SquareValidationSourceException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Get the Trace and Blueprint for additional processing. ---#
        validation_trace = cast(SquareTrace, bootstrap.payload)
        carrier = validation_trace.reference
        blueprint = carrier.extract_blueprint()
        
        # Handle the case where the blueprint is null
        if blueprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationSourceException.MSG,
                    err_code=SquareValidationSourceException.ERR_CODE,
                    ex=SquareCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SquareCarrierEmptyException.MSG,
                        err_code=SquareCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # Handle the case where the Square has an occupation inconsistency.
        if blueprint.is_not_consistent:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationSourceException.MSG,
                    err_code=SquareValidationSourceException.ERR_CODE,
                    ex=SquareOccupantConsistencyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SquareOccupantConsistencyException.MSG,
                        err_code=SquareOccupantConsistencyException.ERR_CODE,
                    )
                )
            )
        # --- PROCESS_THE_ID_ATTRIBUTE. ---#
        id_validation = self.toolkit.blueprint_id_extractor.execute(
            candidate=blueprint,
            blueprint_owner_name=blueprint.domain_class_name,
            blueprint_type=self.toolkit.types.blueprint,
            blueprint_null_exception=self.toolkit.nulls.blueprint,
        )
        # Handle the case where any id in the blueprint is flagged.
        if id_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationSourceException.MSG,
                    err_code=SquareValidationSourceException.ERR_CODE,
                    ex=id_validation.exception,
                )
            )
        # --- PROCESS_THE_NAME_ATTRIBUTE. ---#
        name_validation = self.toolkit.identity_service.validate_name(
            candidate=blueprint.name
        )
        # Handle the case where the name is flagged.
        if name_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationSourceException.MSG,
                    err_code=SquareValidationSourceException.ERR_CODE,
                    ex=name_validation.exception,
                )
            )
        # --- PROCESS_THE_STATE_ATTRIBUTE. ---#
        state_validation = self.toolkit.priming_validator.execute(
            candidate=blueprint.validation_state,
            target_model=SquareState,
            null_exception=SquareStateNullException(),
        )
        # Handle the case where the state is flagged.
        if state_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationSourceException.MSG,
                    err_code=SquareValidationSourceException.ERR_CODE,
                    ex=state_validation.exception,
                )
            )
        # --- PROCESS_THE_COORD_ATTRIBUTE. ---#
        coord_validation = self.toolkit.dependency.coord.concrete_extractor(
            request=CoordValidationRequest(
                item=CoordCarrier(model=blueprint.coord),
                id=IdFactory.next_id(class_name="CoordValidationRequest"),
            )
        )
        # Handle the case where the coord is flagged.
        if coord_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationSourceException.MSG,
                    err_code=SquareValidationSourceException.ERR_CODE,
                    ex=coord_validation.exception,
                )
            )
        # --- PROCESS_THE_OCCUPANT_ATTRIBUTE. ---#
        occupant = blueprint.occupant
        if occupant is not None:
            occupant_validation = self.toolkit.dependency.traveler.concrete_extractor(
                request=TokenValidationRequest(
                    item=TokenCarrier(model=occupant),
                    id=IdFactory.next_id(class_name="TokenValidationRequest")
                )
            )
            # Handle the case where the existing occupant is not safe.
            if occupant_validation.is_failure:
                # Send the exception chain on failure.
                return ValidationResult.failure(
                    SquareValidationSourceException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SquareValidationSourceException.MSG,
                        err_code=SquareValidationSourceException.ERR_CODE,
                        ex=occupant_validation.exception,
                    )
                )
            # Otherwise update the occupant temp variable.
            occupant = cast(Token, occupant_validation.payload)
        
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        id = cast(int, id_validation.payload)
        coord = cast(Coord, coord_validation.payload)
        name = cast(str, name_validation.payload)
        state = cast(SquareState, state_validation.payload)
        
        # --- SEND_THE_WORK_PRODUCT. ---#
        validation = RootSquareValidation(
            id=id,
            coord=coord,
            name=name,
            state=state,
            occupant=occupant,
            validation_trace=validation_trace,
        )
        return ValidationResult.success(validation)
    
    

    