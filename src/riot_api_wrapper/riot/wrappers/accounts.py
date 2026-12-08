import httpx

from riot_api_wrapper.riot.dto.account import AccountDto
from riot_api_wrapper.riot.enums.account_platform import AccountPlatform
from riot_api_wrapper.riot.enums.account_region import AccountRegion
from riot_api_wrapper.riot.api import RiotApiContext

class AccountsWrapper:
    _base_url: str
    _headers: dict[str, str] = {"X-Riot-Token": ''}
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, region: AccountRegion = AccountRegion.AMERICAS):
        self._ctx = ctx
        self._base_url = f"https://{region.value}.api.riotgames.com/riot/account/v1"
        self._headers = {"X-Riot-Token": ctx.api_key}

    async def get_account_by_puuid(self, puuid: str) -> AccountDto:
        url = f"{self._base_url}/accounts/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return AccountDto(
            puuid=data["puuid"],
            game_name=data["gameName"],
            tag_line=data["tagLine"]
        )

    async def get_account_by_riot_id(self, game_name: str, tag_line: str) -> AccountDto:
        url = f"{self._base_url}/accounts/by-riot-id/{game_name}/{tag_line}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        print(data)

        return AccountDto(
            puuid=data["puuid"],
            game_name=data["gameName"],
            tag_line=data["tagLine"]
        )

    async def get_region_by_game_and_puuid(self, game: str, puuid: str) -> AccountRegion:
        url = f"{self._base_url}/region/by-game/{game}/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return AccountRegion(AccountPlatform(data["region"]).region)