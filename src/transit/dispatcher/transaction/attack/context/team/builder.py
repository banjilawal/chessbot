# src/transit/dispatcher/attack/context/team/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.context.team.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


class TeamContextAttack(Attack[TeamContext]):
    """
    Role
        - Transaction Worker
        - Integrity Maintenance
        - Consistency Assurance
        - Attack Process Owner

   Responsibilities:
        1.  Ensure a new Token instance is born safe and reliable.

     Attributes:

    Provides:
        -   def execute(
                    owner: Team,
                    id: int = IdFactory,
                    formation: Formation,
                    rank_service: RankService,
                    identity_service: IdentityService,
                    formation_service: FormationService,
                    team_validator: TeamValidator,
            ) -> AttackResult[Token]

     Super Class:
         Attack
     """
    @classmethod
    @LoggingLevelRouter.monitor
    def attack(
            cls,
            id: Optional[int] = None,
            name: Optional[str] = None,
            arena: Optional[Arena] = None,
            player: Optional[Player] = None,
            color: Optional[GameColor] = None,
            arena_service: ArenaService = ArenaService(),
            player_service: PlayerService = PlayerService(),
            identity_service: IdentityService = IdentityService(),
            color_validator: GameColorValidator = GameColorValidator(),
    ) -> AttackResult[TeamContext]:
        """
        # ACTION:
            1.  If more than one optional param is not-null return an exception in the AttackResult.
            2.  If the enabled param is not certified by the appropriate validating service return an exception in
                the AttackResult. Else, create the TeamContext with attribute-value tuple to send in the AttackResult.
        # PARAMETERS:
            Only one these must be provided:
                *   id (Optional[int])
                *   designation (Optional[int])
                8   arena (Optional[Arena])
                *   owner (Optional[Player])
                *   color (Optional[ArenaColor])
            These Parameters must be provided:
                *   arena_service (ArenaService)
                *   player_certifier (PlayerService)
                *   identity_service (IdentityService)
                *   schema_validator (TeamSchemaValidator)
        # RETURNS:
            *   AttackResult[TeamContext] containing either:
                    - On failure: Exception.
                    - On success: TeamContext in the payload.
        Raises:
            *   ZeroTeamContextFlagsException
            *   TeamContextAttackException
            *   ArenaTeamContextFlagsException
        """
        method = "PieceContextAttack.attack"
        
        # --- Count how many optional parameters are not-null. only one should be not null. ---#
        params = [id, name, arena, player, color]
        param_count = sum(bool(p) for p in params)
        
        # Handle the case where all the optional params are null.
        if param_count == 0:
            # Send the exception chain on failure.
            return AttackResult.failure(
                TeamContextAttackException(
                    msg=f"{method}: {TeamContextAttackException.ERR_CODE}",
                    ex=ZeroTeamContextFlagsException(f"{method}: {ZeroTeamContextFlagsException.ERR_CODE}")
                )
            )
        # Handle the case where more than one optional param is not-null.
        if param_count > 1:
            # Send the exception chain on failure.
            return AttackResult.failure(
                TeamContextAttackException(
                    msg=f"{method}: {TeamContextAttackException.ERR_CODE}",
                    ex=ArenaTeamContextFlagsException(f"{method}: {ArenaTeamContextFlagsException}")
                )
            )
        # --- Route to the appropriate validation/attack branch. ---#
        
        # Attack the id TeamContext if its flag is set.
        if id is not None:
            validation = identity_service.validate_id(candidate=id)
            if validation.is_failure:
                # Send the exception chain on failure.
                return AttackResult.failure(
                    TeamContextAttackException(
                        msg=f"{method}: {TeamContextAttackException.ERR_CODE}",
                        ex=validation.exception
                    )
                )
            # On validation success return an id_TeamContext in the AttackResult.
            return AttackResult.success(payload=TeamContext(id=id))
        
        # Attack the owner TeamContext if its flag is enabled.
        if player is not None:
            validation = player_service.execute.execute(request=player)
            if validation.is_failure:
                # Send the exception chain on failure.
                return AttackResult.failure(
                    TeamContextAttackException(
                        msg=f"{method}: {TeamContextAttackException.ERR_CODE}",
                        ex=validation.exception
                    )
                )
            # On validation success return a player_TeamContext in the AttackResult.
            return AttackResult.success(payload=TeamContext(player=player))
        
        # Attack the arena TeamContext if its flag is enabled.
        if arena is not None:
            validation = arena_service.item_validator.search_service(candidate=arena)
            if validation.is_failure:
                # Send the exception chain on failure.
                return AttackResult.failure(
                    TeamContextAttackException(
                        msg=f"{method}: {TeamContextAttackException.ERR_CODE}",
                        ex=validation.exception
                    )
                )
            # On validation success return an arena_TeamContext in the AttackResult.
            return AttackResult.success(payload=TeamContext(arena=arena))
        
        # Attack the color TeamContext if its flag is enabled.
        if color is not None:
            validation = color_validator.execute(request=color)
            if validation.is_failure:
                # Send the exception chain on failure.
                return AttackResult.failure(
                    TeamContextAttackException(
                        msg=f"{method}: {TeamContextAttackException.ERR_CODE}",
                        ex=validation.exception
                    )
                )
            # On validation success return a color_TeamContext in the AttackResult.
            return AttackResult.success(payload=TeamContext(color=color))
        
        # Return the exception chain if there is no attack route for the context.
        return AttackResult.failure(
            TeamContextAttackException(
                msg=f"{method}: {TeamContextAttackException.ERR_CODE}",
                ex=TeamContextAttackRouteException(f"{method}: {TeamContextAttackRouteException.ERR_CODE}")
            )
        )