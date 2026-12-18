from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.dto.summoner import SummonerDto
from riot_api_wrapper.riot.enums.account.platform import AccountPlatform


class SummonerWrapper:
    _base_url: str
    _headers: dict[str, str]
    _platform: AccountPlatform
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, platform: AccountPlatform = AccountPlatform.BR1):
        self._platform = platform
        self._base_url = f"https://{platform.value}.api.riotgames.com/lol/summoner/v4"
        self._headers = {"X-Riot-Token": ctx.api_key}
        self._ctx = ctx

    async def get_summoner_by_puuid(self, puuid: str) -> SummonerDto:
        url = f"{self._base_url}/summoners/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return SummonerDto.model_validate(res.json())
