import httpx

from riot_api_wrapper.riot.dto.account import AccountDto
from riot_api_wrapper.riot.dto.active_shard import ActiveShardDto
from riot_api_wrapper.riot.enums.account.platform import AccountPlatform
from riot_api_wrapper.riot.enums.account.region import AccountRegion
from riot_api_wrapper.riot.api import RiotApiContext
from riot_api_wrapper.riot.enums.game import Game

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

        return AccountDto.model_validate(res.json())

    #TODO: to implement get_esports_account_by_puuid
    async def get_esports_account_by_puuid(self, puuid: str) -> AccountDto:
        return AccountDto()

    async def get_account_by_riot_id(self, game_name: str, tag_line: str) -> AccountDto:
        url = f"{self._base_url}/accounts/by-riot-id/{game_name}/{tag_line}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return AccountDto.model_validate(res.json())

    #TODO: to implement get_esports_account_by_riot_id
    async def get_esports_account_by_riot_id(self, game_name:str, tag_line: str) -> AccountDto:
        return AccountDto()

    async def get_region_by_game_and_puuid(self, puuid: str, game: Game = Game.LOL) -> AccountRegion:
        if game not in (Game.LOL, Game.TFT):
            raise ValueError("lol or tft")

        url = f"{self._base_url}/region/by-game/{game.value}/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return AccountRegion(AccountPlatform(data["region"]).region)

    async def get_active_shard_by_game_and_puuid(self, puuid: str, game: Game = Game.VAL) -> ActiveShardDto:
        if game not in (Game.VAL, Game.LOR, Game.TWO_XKO):
            raise ValueError("val, lor or 2xko")

        url = f"{self._base_url}/active-shards/by-game/{game.value}/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return ActiveShardDto.model_validate(res.json())

    #TODO: to implement get_account_by_auth_token
    async def get_account_by_auth_token(self, authorization: str) -> AccountDto:
        return AccountDto()

    #TODO: to implement get_esports_account_by_auth_token
    async def get_esports_account_by_auth_token(self, authorization: str):
        return AccountDto()