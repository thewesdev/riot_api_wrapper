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

        return [LeagueEntryDto(
            league_id=entry["leagueId"] if entry.get("leagueId") is not None else '',
            summoner_id=entry["summonerId"] if entry.get("summonerId") is not None else '',
            puuid=entry["puuid"],
            queue_type=entry["queueType"],
            tier=entry["tier"],
            rank=entry["rank"],
            league_points=entry["leaguePoints"],
            wins=entry["wins"],
            losses=entry["losses"],
            hot_streak=entry["hotStreak"],
            veteran=entry["veteran"],
            fresh_blood=entry["freshBlood"],
            inactive=entry["inactive"],
            mini_series=MiniSeriesDto(
                losses=entry["miniSeries"]["losses"],
                progress=entry["miniSeries"]["progress"],
                target=entry["miniSeries"]["target"],
                wins=entry["miniSeries"]["wins"]
            ) if entry.get("miniSeries") is not None else MiniSeriesDto()
        ) for entry in data]
        
