from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.dto.current_game_info import CurrentGameInfoDto
from riot_api_wrapper.riot.enums.account.platform import AccountPlatform


class SpectatorWrapper:
    _base_url: str
    _headers: dict[str, str]
    _platform: AccountPlatform
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, platform: AccountPlatform = AccountPlatform.BR1):
        self._platform = platform
        self._base_url = f"https://{platform.value}.api.riotgames.com/lol/spectator/v5"
        self._headers = {"X-Riot-Token": ctx.api_key}
        self._ctx = ctx

    async def get_current_game_info_by_puuid(self, puuid: str):
        url = f"{self._base_url}/active-games/by-summoner/{puuid}"
        res = await self._ctx.client.get(url=url, headers=self._headers)
        res.raise_for_status()

        return CurrentGameInfoDto.model_validate(res.json())