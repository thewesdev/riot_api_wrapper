from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.dto.platform_data import PlatformDataDto
from riot_api_wrapper.riot.enums.account.platform import AccountPlatform

class StatusWrapper:
    _url: str = ''
    _headers: dict[str, str] = {"X-Riot-Token": ''}
    _ctx : RiotApiContext

    def __init__(self, ctx: RiotApiContext, platform: AccountPlatform = AccountPlatform.BR1):
        self._url = f"https://{platform.value}.api.riotgames.com/lol/status/v4/platform-data"
        self._platform = platform
        self._ctx = ctx
        self._headers = {"X-Riot-Token": ctx.api_key}
    
    async def get_platform_data(self) -> PlatformDataDto:
        res = await self._ctx.client.get(self._url, headers=self._headers)
        res.raise_for_status()

        return PlatformDataDto.model_validate(res.json())

