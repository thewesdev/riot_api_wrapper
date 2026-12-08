import asyncio

from .riot.dto.api_type import ApiTypeDto
from .riot.api import RiotApi

from os import getenv
from dotenv import load_dotenv

load_dotenv(override=True)

client = RiotApi(getenv("RIOT_API_KEY"), ApiTypeDto.PERSONAL)

async def _main() -> None:
    account = (await client.accounts.get_account_by_riot_id("condecalvula", "vampr"))

    print(f"{account.game_name}#{account.tag_line}")
    print((await client.accounts.get_region_by_game_and_puuid("lol", account.puuid)).value)
    print((await client.mastery.get_total_mastery_score_by_puuid(account.puuid)))
    #print((await client.mastery.get_masteries_by_puuid(account.puuid)))
    print((await client.champion.get_champion_rotation()))
    print((await client.clash.get_active_players_by_puuid(account.puuid)))
    print((await client.clash.get_tournaments()))

def main() -> None:
    asyncio.run(_main())