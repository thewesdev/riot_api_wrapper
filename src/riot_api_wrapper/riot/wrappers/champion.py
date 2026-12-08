from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.dto.champion_info import ChampionInfoDto

class ChampionWrapper:
    _url: str = "https://br1.api.riotgames.com/lol/platform/v3/champion-rotations"
    _headers: dict[str, str] = {"X-Riot-Token": ''}
    _ctx : RiotApiContext

    def __init__(self, ctx: RiotApiContext):
        self._ctx = ctx
        self._headers = {"X-Riot-Token": ctx.api_key}
    
    async def get_champion_rotation(self) -> ChampionInfoDto:
        res = await self._ctx.client.get(self._url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return ChampionInfoDto(
            new_player = [int(champion_id) for champion_id in data["newplayer"]],
            sr = [int(champion_id) for champion_id in data["sr"]],
        )

