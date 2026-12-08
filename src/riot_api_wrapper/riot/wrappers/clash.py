from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.enums.account_platform import AccountPlatform
from riot_api_wrapper.riot.dto.player import PlayerDto, Position, Role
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

        return [PlayerDto(
            puuid=player["puuid"],
            team_id=player["teamId"],
            position=player["position"],
            role=player["role"]
        ) for player in data]

    async def get_player_team_by_team_id(self, team_id: str) -> TeamDto:
        url = f"{self._base_url}/teams/{team_id}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return TeamDto(
            id=data["id"],
            tournament_id=data["id"],
            name=data["name"],
            icon_id=data["icon_id"],
            tier=data["tier"],
            captain=data["captain"],
            abbreviation=data["abbreviation"],
            players=[PlayerDto(
                puuid=player["puuid"],
                team_id=player["teamId"],
                position=Position(player["position"]),
                role=Role(player["role"])
            ) for player in data["players"]]
        )

    async def get_tournaments(self) -> list[TournamentDto]:
        url = f"{self._base_url}/tournaments"
        res = await self._ctx.client.get(url, headers= self._headers)
        res.raise_for_status()
        data = res.json()

        return [TournamentDto(
            id=tournament["id"],
            theme_id=tournament["themeId"],
            name_key=tournament["nameKey"],
            name_key_secondary=tournament["namekeySecondary"],
            schedule=[TournamentPhaseDto(
                id=tournament_phase["id"],
                registration_time=tournament_phase["registrationTime"],
                start_time=tournament_phase["startTime"],
                cancelled=tournament_phase["cancelled"]
            ) for tournament_phase in tournament["schedule"]]
        ) for tournament in data]

    async def get_tournaments_by_team_id(self, team_id: str) -> TournamentDto:
        url = f"{self._base_url}/tournaments/{team_id}"
        res = await self._ctx.client.get(url, headers= self._headers)
        res.raise_for_status()
        data = res.json()

        return TournamentDto(
            id=data["id"],
            theme_id=data["themeId"],
            name_key=data["nameKey"],
            name_key_secondary=data["namekeySecondary"],
            schedule=[TournamentPhaseDto(
                id=tournament_phase["id"],
                registration_time=tournament_phase["registrationTime"],
                start_time=tournament_phase["startTime"],
                cancelled=tournament_phase["cancelled"]
            )for tournament_phase in data["schedule"]]
        )

    async def get_tournaments_by_tournament_id(self, tournament_id: str) -> TournamentDto:
        url = f"{self._base_url}/tournaments/{tournament_id}"
        res = await self._ctx.client.get(url, headers= self._headers)
        res.raise_for_status()
        data = res.json()

        return TournamentDto(
            id=data["id"],
            theme_id=data["themeId"],
            name_key=data["nameKey"],
            name_key_secondary=data["namekeySecondary"],
            schedule=[TournamentPhaseDto(
                id=tournament_phase["id"],
                registration_time=tournament_phase["registrationTime"],
                start_time=tournament_phase["startTime"],
                cancelled=tournament_phase["cancelled"]
            )for tournament_phase in data["schedule"]]
        )