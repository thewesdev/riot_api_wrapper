from riot_api_wrapper.riot.dto.model import DtoModel
from riot_api_wrapper.riot.enums.game import Game

class ActiveShardDto(DtoModel):
    puuid: str = ''
    game: Game = Game.VAL
    active_shard: str = ''