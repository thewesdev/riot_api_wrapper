from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.dto.league.entry import LeagueEntryDto
from riot_api_wrapper.riot.dto.league.item import LeagueItemDto
from riot_api_wrapper.riot.dto.league.list import LeagueListDto
from riot_api_wrapper.riot.dto.mini_series import MiniSeriesDto
from riot_api_wrapper.riot.enums.account.platform import AccountPlatform
from riot_api_wrapper.riot.enums.division import Division
from riot_api_wrapper.riot.enums.queue_type import QueueType
from riot_api_wrapper.riot.enums.tier import Tier

class LeagueWrapper:
    _base_url: str
    _headers: dict[str, str]
    _platform: AccountPlatform
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, platform: AccountPlatform = AccountPlatform.BR1):
        self._base_url = f"https://{platform.value}.api.riotgames.com/lol/league/v4"
        self._platform = platform
        self._headers = {"X-Riot-Token": ctx.api_key}
        self._ctx = ctx

    async def get_challenger_league_entries_by_queue(self, queue: QueueType) -> LeagueListDto:
        url = f"{self._base_url}/challengerleagues/by-queue/{queue.value}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return LeagueListDto.model_validate(res.json())

    async def get_league_entries_by_puuid(self, puuid: str) -> list[LeagueEntryDto]:
        url = f"{self._base_url}/entries/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return [LeagueEntryDto.model_validate(entry) for entry in data]

    async def get_league_entries(self, queue: QueueType, tier: Tier, division: Division, page: int = 1) -> list[LeagueEntryDto]:
        url = f"{self._base_url}/entries/{queue.value}/{tier.value}/{division.value}?page={page}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return [LeagueEntryDto.model_validate(entry) for entry in data]

    async def get_grandmaster_league_entries_by_queue(self, queue: QueueType) -> LeagueListDto:
        url = f"{self._base_url}/grandmasterleagues/by-queue/{queue.value}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return LeagueListDto.model_validate(res.json())

    async def get_master_league_entries_by_queue(self, queue: QueueType) -> LeagueListDto:
        url = f"{self._base_url}/masterleagues/by-queue/{queue.value}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return LeagueListDto.model_validate(res.json())