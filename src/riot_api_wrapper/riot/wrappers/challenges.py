from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.dto.challenge.config_info import ChallengeConfigInfoDto
from riot_api_wrapper.riot.enums.account.platform import AccountPlatform
from riot_api_wrapper.riot.dto.apex_player_info import ApexPlayerInfoDto
from riot_api_wrapper.riot.enums.level import Level
from riot_api_wrapper.riot.dto.player.info import PlayerInfoDto

class ChallengesWrapper:
    _base_url: str
    _headers: dict[str, str] = {"X-Riot-Token": ''}
    _platform: AccountPlatform
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, platform: AccountPlatform = AccountPlatform.BR1):
        self._ctx = ctx
        self._platform = platform
        self._base_url = f"https://{platform.value}.api.riotgames.com/lol/challenges/v1"
        self._headers = {"X-Riot-Token": ctx.api_key}

    async def get_challenge_configs(self):
        url = f"{self._base_url}/challenges/config"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return [ChallengeConfigInfoDto.model_validate(conf) for conf in data]

    async def get_challenge_percentiles(self):
        url = f"{self._base_url}/challenges/percentiles"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return res.json()

    async def get_challenge_by_challenge_id(self, challenge_id: int):
        url = f"{self._base_url}/challenges/{challenge_id}/config"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return ChallengeConfigInfoDto.model_validate(res.json())
    
    async def get_leaderboard_by_level(self, challenge_id: int, level: Level = Level.CHALLENGER, limit: int | None = None):
        url = f"{self._base_url}/challenges/{challenge_id}/leaderboards/by-level/{level.value}"
        res = await self._ctx.client.get(url, headers=self._headers, params = {"limit": limit})
        res.raise_for_status()
        data = res.json()

        return [ApexPlayerInfoDto.model_validate(leader) for leader in data]

    async def get_challenge_percentiles_by_challenge_id(self, challenge_id: int):
        url = f"{self._base_url}/challenges/{challenge_id}/percentiles"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return res.json()

    async def get_player_info_by_puuid(self, puuid: str):
        url = f"{self._base_url}/player-data/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()

        return PlayerInfoDto.model_validate(res.json())