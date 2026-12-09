from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.enums.account_platform import AccountPlatform
from riot_api_wrapper.riot.enums.division import Division
from riot_api_wrapper.riot.dto.league_entry import LeagueEntryDto
from riot_api_wrapper.riot.dto.mini_series import MiniSeriesDto
from riot_api_wrapper.riot.enums.queue_type import QueueType
from riot_api_wrapper.riot.enums.tier import Tier


class LeagueExpWrapper:
    _base_url: str
    _headers: dict[str, str] = {"X-Riot-Token": ''}
    _platform: AccountPlatform
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, platform: AccountPlatform = AccountPlatform.BR1):
        self._base_url = f"https://{platform.value}.api.riotgames.com/lol/league-exp/v4"
        self._headers = {"X-Riot-Token": ctx.api_key}
        self._platform = platform
        self._ctx = ctx

    async def get_league_entries(self, queue: QueueType, tier: Tier, division: Division, page: int = 1):
        url = f"{self._base_url}/entries/{queue.value}/{tier.value}/{division.value}?page={page}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return [LeagueEntryDto.model_validate(entry) for entry in data]
        
