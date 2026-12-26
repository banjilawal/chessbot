# src/logic/square/database/kernel/operation/roster/exception.py

"""
Module: logic.square.database.kernel.operation.roster.operation
Author: Banji Lawal
Created: 2026-02-22
version: 1.0.0
"""

from __future__ import annotations

from copy import deepcopy

from logic.square import (
    InterruptedRosterDeploymentException, RosterAlreadyDeployedException, Square, SquareStackRosterHandlerException,
    SquareStackService, UnderstrengthRosterDeploymentException,
)
from logic.team import Team, TeamService
from domain.model.searchable.state import Token, TokenContext, TokenNotFoundException
from system import LoggingLevelRouter, SearchResult, UpdateResult

class SquareStackRosterHandler:
    """
    Role:Handler. Utility, Transport, Utilities, Update Management,

    Responsibilities:
    1.  Transfers Team.roster members to their opening squares.

    Super Class:
    None

    Provides:


    # INHERITED ATTRIBUTES:
    None

    Attributes:
        Local:
        None

        Inherited:
        None

    # LOCAL METHODS:
        *   form_team(
                team: Team,
                square_stack: SquareStackService,
                team_service: TeamService = TeamService()
            ) -> UpdateResult[Team]

    # INHERITED METHODS:
    None
    """
    @classmethod
    @LoggingLevelRouter.monitor
    def deploy_roster_on_stack(
            cls,
            team: Team,
            team_service: TeamService,
            square_stack: SquareStackService,
    ) -> UpdateResult[Team]:
        """
        # ACTION:
            The schema is also updated but team is not tied to the schema. Its easier to verify and not
            used anymore.
            1.  If the team fails its validation checks send the exception chain and team back in the
                UpdatedResult.
            2.  Iff the team has already been deployed or is at partial strength send the exception chain
                and team in the UpdatedResult.
            3.  Make a deep copy of the pre-deployment team.
                    *   The deep copy can be sent back instead of doing an expensive rollback.
                    *   If the update succeeds the client can use the pre-deployment copy for
                        verifying correctness.
            4.  Iterate through the squares in the schema and search the roster for tokens which open on the
                squares. If any search fails send the exception chain and the pre-deployment team back.
            5.  For each successful search, handoff the token to the integrity service. If any occupation
                fails send the exception chain and the pre-deployment team back.
            6.  After the loop completes, if some tokens were not deployed, send the exception chain and
                the pre-deployment team back.
            7.  The update was successful send the pre-deployment team and updated teams back to the caller.
        Args:
            team: Team
            team_service: TeamService
            square_stack: SquareStackService
        Returns:
            UpdateResult[Team]
        Raises:
            TokenNotFoundException
            RosterAlreadyDeployedException
            SquareStackRosterHandlerException
            UnderstrengthRosterDeploymentException
            InterruptedRosterDeploymentException
        """
        method = "SquareStackRosterHandler.deploy_roster_on_stack"
        
        # Handle the case where the team does not pass a validation check.
        team_validation = team_service.execute.execute(request=team)
        if team_validation.is_failure:
            # Send the exception chain on failure.
            return UpdateResult.update_failure(
                original=team,
                exception=SquareStackRosterHandlerException(
                    cls_mthd=method,
                    cls_name=cls.__name__,
                    msg=SquareStackRosterHandlerException.MSG,
                    err_code=SquareStackRosterHandlerException.ERR_CODE,
                    ex=team_validation.exception
                )
            )
        # Handle the case where the team has already been deployed
        if team.roster.is_deployed_on_board:
            # Send the exception chain on failure.
            return UpdateResult.update_failure(
                original=team,
                exception=SquareStackRosterHandlerException(
                    cls_mthd=method,
                    cls_name=cls.__name__,
                    msg=SquareStackRosterHandlerException.MSG,
                    err_code=SquareStackRosterHandlerException.ERR_CODE,
                    ex=RosterAlreadyDeployedException(
                        var="team.roster",
                        msg=RosterAlreadyDeployedException.MSG,
                        err_code=RosterAlreadyDeployedException.ERR_CODE,
                    )
                )
            )
        # Handle the case where the team is not at full strength.
        if  0 < team.roster.rule_count < Team.MAX_ROSTER_SIZE:
            # Send the exception chain on failure.
            return UpdateResult.update_failure(
                original=team,
                exception=SquareStackRosterHandlerException(
                    cls_mthd=method,
                    cls_name=cls.__name__,
                    msg=SquareStackRosterHandlerException.MSG,
                    err_code=SquareStackRosterHandlerException.ERR_CODE,
                    ex=UnderstrengthRosterDeploymentException(
                        var="team.roster",
                        msg=UnderstrengthRosterDeploymentException.MSG,
                        err_code=UnderstrengthRosterDeploymentException.ERR_CODE,
                    )
                )
            )
        # --- The validation checks were passed, make a deep copy of the team and run deployment steps ---#
        pre_deployment_team = deepcopy(team)
        
        deployment_count = 0
        for square in square_stack.items:
            token_search_result = cls._get_forming_token(
                team=team,
                square=square
            )
            # Handle the case where the token search is not successful.
            if token_search_result.is_failure:
                # Avoid an expensive rollback by sending the pre-deployment team and the exception chain on failure.
                return UpdateResult.update_failure(
                    original=team,
                    exception=SquareStackRosterHandlerException(
                        cls_mthd=method,
                        cls_name=cls.__name__,
                        msg=SquareStackRosterHandlerException.MSG,
                        err_code=SquareStackRosterHandlerException.ERR_CODE,
                        ex=token_search_result.exception
                    )
                )
            # --- Transfer the successfully found subject to its opening square. ---#
            team_update_result = cls._transfer_token_to_home_square(
                team=team,
                home_square=square,
                square_stack=square_stack,
                token=token_search_result.authorization_applicant[0],
            )
            # Handle the case where the update is not completed.
            if team_update_result.is_failure:
                # Avoid an expensive rollback by sending the pre-deployment team and the exception chain on failure.
                return UpdateResult.update_failure(
                    original=team,
                    exception=SquareStackRosterHandlerException(
                        cls_mthd=method,
                        cls_name=cls.__name__,
                        msg=SquareStackRosterHandlerException.MSG,
                        err_code=SquareStackRosterHandlerException.ERR_CODE,
                        ex=team_update_result.exception
                    )
                )
            # --- Increment the deployment count. ---#
            deployment_count += 1
            
        # Handle the case where some roster members were not deployed.
        if deployment_count != Team.MAX_ROSTER_SIZE or not team.roster.no_recurrences_exist:
            # Avoid an expensive rollback by sending the pre-deployment team and the exception chain on failure.
            return UpdateResult.update_failure(
                original=team,
                exception=SquareStackRosterHandlerException(
                    cls_mthd=method,
                    cls_name=cls.__name__,
                    msg=SquareStackRosterHandlerException.MSG,
                    err_code=SquareStackRosterHandlerException.ERR_CODE,
                    ex=InterruptedRosterDeploymentException(
                        var="team.roster",
                        msg=InterruptedRosterDeploymentException.MSG,
                        err_code=InterruptedRosterDeploymentException.ERR_CODE,
                    )
                )
            )
        # --- Send the success result to the caller. ---#
        return UpdateResult.update_success(original=pre_deployment_team, updated=team)
    
    @classmethod
    @LoggingLevelRouter.monitor
    def _get_forming_token(cls, team: Team, square: Square,) -> UpdateResult[Token]:
        method = "SquareStackRosterHandler._search_for_home_square"
        
        pre_deployment_team = deepcopy(team)
        # Find the roster member's opening square.
        token_search_result = team.roster.execute(context=TokenContext(home_square=square.name))
        
        # Handle the case where the search is not completed.
        if token_search_result.is_failure:
            # Avoid an expensive rollback by sending the pre-deployment team and the exception chain on failure.
            return UpdateResult.update_failure(
                original=pre_deployment_team,
                exception=SquareStackRosterHandlerException(
                    cls_mthd=method,
                    cls_name=cls.__name__,
                    msg=SquareStackRosterHandlerException.MSG,
                    err_code=SquareStackRosterHandlerException.ERR_CODE,
                    ex=token_search_result.exception
                )
            )
        # Handle the case where the opening square is not found.
        if token_search_result.is_failure:
            # Avoid an expensive rollback by sending the pre-deployment team and the exception chain on failure.
            return UpdateResult.update_failure(
                original=pre_deployment_team,
                exception=SquareStackRosterHandlerException(
                    cls_mthd=method,
                    cls_name=cls.__name__,
                    msg=SquareStackRosterHandlerException.MSG,
                    err_code=SquareStackRosterHandlerException.ERR_CODE,
                    ex=TokenNotFoundException(
                        var="home_square",
                        val=f"{square.name}",
                        msg=f"Token that deploys to square {square.name} not found.",
                        err_code=TokenNotFoundException.ERR_CODE,
                    )
                )
            )
        # --- Send the success result to the caller. ---#
        return SearchResult.success(token_search_result.authorization_applicant, )
    
    @classmethod
    @LoggingLevelRouter.monitor
    def _transfer_token_to_home_square(
            cls,
            team: Team,
            token: Token,
            home_square: Square,
            square_stack: SquareStackService,
    ) -> UpdateResult[Square]:
        method = "SquareStackRosterHandler._transfer_token_to_home_square"
    
        pre_deployment_team = deepcopy(team)
        # --- Handoff the square's occupation to the integrity service. ---#
        square_update_result = square_stack.microservice.occupy_stack_square(
            token=token,
            square=home_square,
        )
        # Handle the case where the occupation fails.
        if square_update_result.is_failure:
            # Avoid an expensive rollback by sending the pre-deployment team and the exception chain on failure.
            return UpdateResult.update_failure(
                original=pre_deployment_team,
                exception=SquareStackRosterHandlerException(
                    cls_mthd=method,
                    cls_name=cls.__name__,
                    msg=SquareStackRosterHandlerException.MSG,
                    err_code=SquareStackRosterHandlerException.ERR_CODE,
                    ex=square_update_result.exception
                )
            )
        # --- Send the success result to the caller. ---#
        return UpdateResult.update_success(original=pre_deployment_team, updated=team)