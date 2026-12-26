# src/production/stream/source/model/encounter/analyzer.py

"""
Module: production.stream.source.model.encounter.source
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from assurance import EncounterLayerToolkit
from bootstrap import EncounterValidationLoader
from config import NumericSetting
from domain import Encounter, Maneuver, Square, Token
from production import EncounterTrace, ModelModelValidationTracer, RootEncounterValidation
from request import ManeuverValidationRequest, SquareValidationRequest, TokenValidationRequest
from transit import ManeuverCarrier, SquareCarrier, TokenCarrier
from util import IdFactory, LoggingLevelRouter


class EncounterModelModelValidationTracer(ModelModelValidationTracer[Encounter]):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Runs safety checks on Encounter super class, then send a 
            RootEncounterValidation for additional processing.

    Attributes:
        loader: EncounterLoader

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[RootEncounterValidation]

    Super Class:
        RootValidationSource
    """
    
    def __init__(
            self,
            loader: Optional[EncounterValidationLoader] | None = None
    ):
        """
        Args:
            loader: Optional[EncounterLoader]
        """
        super().__init__(loader=loader or EncounterValidationLoader())
    
    @property
    def loader(self) -> EncounterValidationLoader:
        return cast(EncounterValidationLoader, super().loader)
    
    @property
    def toolkit(self) -> EncounterLayerToolkit:
        return self.loader.toolkit
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[RootEncounterValidation]:
        """
        Assure a candidate's properties are reference for an Encounter

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The Loader fails.
                    -   Token, Formation, Deployment, id, or HomeSquare are flagged.
                    -   The position_table_generator fails.
            2.  Otherwise, send a RootEncounterValidation in the success result.
        Args:
            candidate: Any
        Returns:
           ValidationResult[RootEncounterValidation]
        Raises:
            RootEncounterValidationSourceException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where the loader cannot be extracted.
        bootstrap = self.loader.execute(candidate)
        if bootstrap.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationSourceException.MSG,
                    err_code=EncounterValidationSourceException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Get the Trace and Blueprint for additional processing. ---#
        validation_trace = cast(EncounterTrace, bootstrap.payload)
        reference = validation_trace.reference
        blueprint = reference.extract_blueprint()
        
        # Handle the case where the blueprint is null
        if blueprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationSourceException.MSG,
                    err_code=EncounterValidationSourceException.ERR_CODE,
                    ex=EncounterCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EncounterCarrierEmptyException.MSG,
                        err_code=EncounterCarrierEmptyException.ERR_CODE,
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
                EncounterValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationSourceException.MSG,
                    err_code=EncounterValidationSourceException.ERR_CODE,
                    ex=id_validation.exception,
                )
            )
        # --- PROCESS_THE_LOCATION_ATTRIBUTE. ---#
        location_validation = self.toolkit.dependency.square.concrete_extractor(
            request=SquareValidationRequest(
                item=SquareCarrier(model=blueprint.location),
                id=IdFactory.next_id(class_name="Request"),
            )
        )
        # Handle the case where the location is flagged.
        if location_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationSourceException.MSG,
                    err_code=EncounterValidationSourceException.ERR_CODE,
                    ex=location_validation.exception,
                )
            )
        # --- PROCESS_THE_VICTIM_ATTRIBUTE. ---#
        victim_validation = self.toolkit.dependency.token.concrete_extractor(
            request=TokenValidationRequest(
                item=TokenCarrier(model=blueprint.victim),
                id=IdFactory.next_id(class_name="Request"),
            )
        )
        # Handle the case where the victim is unsafe.
        if victim_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationSourceException.MSG,
                    err_code=EncounterValidationSourceException.ERR_CODE,
                    ex=victim_validation.exception,
                )
            )
        # --- PROCESS_THE_ATTACKER_MANEUVER_ATTRIBUTE. ---#
        attacker_maneuver_validation = self.toolkit.dependency.maneuver.concrete_extractor(
            request=ManeuverValidationRequest(
                item=ManeuverCarrier(model=blueprint.attacker_maneuver),
                id=IdFactory.next_id(class_name="Request"),
            )
        )
        # Handle the case where the maneuver is flagged.
        if attacker_maneuver_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationSourceException.MSG,
                    err_code=EncounterValidationSourceException.ERR_CODE,
                    ex=attacker_maneuver_validation.exception,
                )
            )
        # --- PROCESS_THE_ATTACKER_REWARD_ATTRIBUTE. ---#
        attacker_reward = self.toolkit.number_validator.execute(
            candidate=blueprint.attacker_reward,
            floor=NumericSetting.floor(),
            ceiling=NumericSetting.ceiling(),
        )
        # Handle the case where attacker_reward is unsafe.
        if attacker_reward.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationSourceException.MSG,
                    err_code=EncounterValidationSourceException.ERR_CODE,
                    ex=attacker_reward.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        id = cast(int, id_validation.payload)
        victim = cast(Token, victim_validation.payload)
        location = cast(Square, location_validation.payload)
        attacker_reward = cast(int, attacker_reward.payload)
        attacker_maneuver = cast(Maneuver, attacker_maneuver_validation.payload)
        attacker = attacker_maneuver.traveler
        
        # Handle the case where the victim and attacker are the same.
        if victim == attacker:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationSourceException.MSG,
                    err_code=EncounterValidationSourceException.ERR_CODE,
                    ex=TokenAttackingItselfException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TokenAttackingItselfException.MSG,
                        err_code=TokenAttackingItselfException.ERR_CODE,
                    )
                )
            )
        # Handle the case where the attacker and victim belong to the same team.
        if victim.is_friend(attacker):
            # Send the exception chain on failure.
            return ValidationResult.failure(
                EncounterValidationSourceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EncounterValidationSourceException.MSG,
                    err_code=EncounterValidationSourceException.ERR_CODE,
                    ex=FriendlyFireAttackException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=FriendlyFireAttackException.MSG,
                        err_code=FriendlyFireAttackException.ERR_CODE,
                    )
                )
            )
        # --- SEND_THE_WORK_PRODUCT. ---#
        validation = RootEncounterValidation(
            id=id,
            victim=victim,
            location=location,
            attacker_reward=attacker_reward,
            attacker_maneuver=attacker_maneuver,
            validation_trace=validation_trace,
        )
        return ValidationResult.success(validation)

    