from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.enums.account.platform import AccountPlatform
from riot_api_wrapper.riot.dto.player.player import PlayerDto, Position, Role
from riot_api_wrapper.riot.dto.team import TeamDto
from riot_api_wrapper.riot.dto.tournament import TournamentDto, TournamentPhaseDto

class ClashWrapper:
    _base_url: str
    _headers: dict[str, str] = {"X-Riot-Token": ''}
    _platform: AccountPlatform
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, platform: AccountPlatform = AccountPlatform.BR1):
        self._platform = platform
        self._base_url = f"https://{platform.value}.api.riotgames.com/lol/clash/v1"
        self._headers = {"X-Riot-Token": ctx.api_key}
        self._ctx = ctx

    async def get_active_players_by_puuid(self, puuid: str) -> list[PlayerDto]:
        url = f"{self._base_url}/players/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return [PlayerDto.model_validate(player) for player in data]

    async def get_player_team_by_team_id(self, team_id: str) -> TeamDto:
        url = f"{self._base_url}/teams/{team_id}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return TeamDto.model_validate(res.json())

    async def get_tournaments(self) -> list[TournamentDto]:
        url = f"{self._base_url}/tournaments"
        res = await self._ctx.client.get(url, headers= self._headers)
        res.raise_for_status()
        data = res.json()

        return [TournamentDto.model_validate(tournament) for tournament in data]

    async def get_tournaments_by_team_id(self, team_id: str) -> TournamentDto:
        url = f"{self._base_url}/tournaments/{team_id}"
        res = await self._ctx.client.get(url, headers= self._headers)
        res.raise_for_status()

        return TournamentDto.model_validate(res.json())

    async def get_tournaments_by_tournament_id(self, tournament_id: str) -> TournamentDto:
        url = f"{self._base_url}/tournaments/{tournament_id}"
        res = await self._ctx.client.get(url, headers= self._headers)
        res.raise_for_status()

        return TournamentDto.model_validate(res.json())