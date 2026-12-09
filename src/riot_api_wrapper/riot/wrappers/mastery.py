import httpx

from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.enums.account.platform import AccountPlatform
from riot_api_wrapper.riot.dto.champion.mastery import ChampionMasteryDto, NextSeasonMilestoneDto, RewardConfigDto 

class MasteryWrapper:
    _base_url: str
    _headers: dict[str, str] = {"X-Riot-Token": ''}
    _platform: AccountPlatform
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, platform: AccountPlatform = AccountPlatform.BR1):
        self._ctx = ctx
        self._platform = platform
        self._base_url = f"https://{platform.value}.api.riotgames.com/lol/champion-mastery/v4"
        self._headers = {"X-Riot-Token": ctx.api_key}

    async def get_masteries_by_puuid(self, puuid: str) -> list[ChampionMasteryDto]:
        url = f"{self._base_url}/champion-masteries/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return [ChampionMasteryDto.model_validate(mastery) for mastery in data]

    async def get_mastery_by_puuid_and_champion_id(self, puuid: str, champion_id: int) -> ChampionMasteryDto:
        url = f"{self._base_url}/champion-masteries/by-puuid/{puuid}/by-champion/{champion_id}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return ChampionMasteryDto.model_validate(res.json())

    async def get_top_champion_masteries_by_puuid(self, puuid: str, count: int = 3):
        url = f"{self._base_url}/champion-masteries/by-puuid/{puuid}/top?count={count}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return [ChampionMasteryDto.model_validate(mastery) for mastery in data]

    async def get_total_mastery_score_by_puuid(self, puuid: str):
        url = f"{self._base_url}/scores/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        
        return res.json()