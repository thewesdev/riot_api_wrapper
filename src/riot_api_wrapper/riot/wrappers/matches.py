from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.dto.match.match import MatchDto
from riot_api_wrapper.riot.dto.match.replay import ReplayDto
from riot_api_wrapper.riot.dto.match.timeline import TimelineDto
from riot_api_wrapper.riot.enums.account.region import AccountRegion
from riot_api_wrapper.riot.enums.match_type import MatchType

class MatchWrapper:
    _base_url: str
    _headers: dict[str, str]
    _region: AccountRegion
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, region: AccountRegion = AccountRegion.AMERICAS):
        self._region = region
        self._base_url = f"https://{region.value}.api.riotgames.com/lol/match/v5"
        self._headers = {"X-Riot-Token": ctx.api_key}
        self._ctx = ctx

    async def get_matches_by_puuid(
            self,
            puuid: str,
            start_time: int | None = None,
            end_time: int | None = None,
            queue: int | None = None,
            type: MatchType | None = None,
            start: int = 0,
            count: int = 20
        ) -> list[str]:
        url = f"{self._base_url}/matches/by-puuid/{puuid}/ids"
        res = await self._ctx.client.get(
            url,
            headers=self._headers,
            params={
                "start_time": start_time,
                "end_time": end_time,
                "queue": queue,
                "type": type.value if type is not None else None,
                "start": start,
                "count": count
            })
        res.raise_for_status()
        data = res.json()

        return [match_id for match_id in data]

    async def get_match_by_match_id(self, match_id: str) -> MatchDto:
        url = f"{self._base_url}/matches/{match_id}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return MatchDto.model_validate(res.json())

    async def get_match_timeline_by_match_id(self, match_id: str) -> TimelineDto:
        url = f"{self._base_url}/matches/{match_id}/timeline"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return TimelineDto.model_validate(res.json())

    #TODO: to implement get_match_replay_by_match_id
    async def get_match_replay_by_match_id(self, match_id: str) -> ReplayDto:
        return ReplayDto()