from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.dto.league_entry import LeagueEntryDto
from riot_api_wrapper.riot.dto.league_item import LeagueItemDto
from riot_api_wrapper.riot.dto.league_list import LeagueListDto
from riot_api_wrapper.riot.dto.mini_series import MiniSeriesDto
from riot_api_wrapper.riot.enums.account_platform import AccountPlatform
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
        data = res.json()

        return LeagueListDto(
            league_id=data["leagueId"] if data.get("leagueId") is not None else '',
            entries=[LeagueItemDto(
                fresh_blood=item["freshBlood"],
                wins=item["wins"],
                mini_series=MiniSeriesDto(
                    losses=item["miniSeries"]["losses"],
                    progress=item["miniSeries"]["progress"],
                    target=item["miniSeries"]["target"],
                    wins=item["miniSeries"]["wins"]
                ) if item.get("miniSeries") is not None else MiniSeriesDto(),
                inactive=item["inactive"],
                veteran=item["veteran"],
                hot_streak=item["hotStreak"],
                rank=Division(item["rank"]),
                league_points=item["leaguePoints"],
                losses=item["losses"],
                puuid=item["puuid"]
            ) for item in data["entries"]],
            tier=Tier(data["tier"]),
            name=data["name"] if data.get("name") is not None else '',
            queue=QueueType(data["queue"])
        )

    async def get_league_entries_by_puuid(self, puuid: str) -> list[LeagueEntryDto]:
        url = f"{self._base_url}/entries/by-puuid/{puuid}"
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

    async def get_league_entries(self, queue: QueueType, tier: Tier, division: Division, page: int = 1) -> list[LeagueEntryDto]:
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

    async def get_grandmaster_league_entries_by_queue(self, queue: QueueType) -> LeagueListDto:
        url = f"{self._base_url}/grandmasterleagues/by-queue/{queue.value}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return LeagueListDto(
            league_id=data["leagueId"] if data.get("leagueId") is not None else '',
            entries=[LeagueItemDto(
                fresh_blood=item["freshBlood"],
                wins=item["wins"],
                mini_series=MiniSeriesDto(
                    losses=item["miniSeries"]["losses"],
                    progress=item["miniSeries"]["progress"],
                    target=item["miniSeries"]["target"],
                    wins=item["miniSeries"]["wins"]
                ) if item.get("miniSeries") is not None else MiniSeriesDto(),
                inactive=item["inactive"],
                veteran=item["veteran"],
                hot_streak=item["hotStreak"],
                rank=Division(item["rank"]),
                league_points=item["leaguePoints"],
                losses=item["losses"],
                puuid=item["puuid"]
            ) for item in data["entries"]],
            tier=Tier(data["tier"]),
            name=data["name"] if data.get("name") is not None else '',
            queue=QueueType(data["queue"])
        )

    async def get_master_league_entries_by_queue(self, queue: QueueType) -> LeagueListDto:
        url = f"{self._base_url}/masterleagues/by-queue/{queue.value}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return LeagueListDto(
            league_id=data["leagueId"] if data.get("leagueId") is not None else '',
            entries=[LeagueItemDto(
                fresh_blood=item["freshBlood"],
                wins=item["wins"],
                mini_series=MiniSeriesDto(
                    losses=item["miniSeries"]["losses"],
                    progress=item["miniSeries"]["progress"],
                    target=item["miniSeries"]["target"],
                    wins=item["miniSeries"]["wins"]
                ) if item.get("miniSeries") is not None else MiniSeriesDto(),
                inactive=item["inactive"],
                veteran=item["veteran"],
                hot_streak=item["hotStreak"],
                rank=Division(item["rank"]),
                league_points=item["leaguePoints"],
                losses=item["losses"],
                puuid=item["puuid"]
            ) for item in data["entries"]],
            tier=Tier(data["tier"]),
            name=data["name"] if data.get("name") is not None else '',
            queue=QueueType(data["queue"])
        )