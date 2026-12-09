import asyncio

from riot_api_wrapper.riot.enums.division import Division
from riot_api_wrapper.riot.enums.queue_type import QueueType
from riot_api_wrapper.riot.enums.tier import Tier

from .riot.enums.api_type import ApiType
from .riot.api import RiotApi

from os import getenv
from dotenv import load_dotenv

load_dotenv(override=True)

client = RiotApi(getenv("RIOT_API_KEY"), ApiType.PERSONAL)

async def _main() -> None:
    account = (await client.accounts.get_account_by_riot_id("condecalvula", "vampr"))
    matches = (await client.match.get_matches_by_puuid(account.puuid))

    print(f"{account.game_name}#{account.tag_line}")
    # print((await client.accounts.get_region_by_game_and_puuid("lol", account.puuid)).value)
    # print((await client.mastery.get_total_mastery_score_by_puuid(account.puuid)))
    # print((await client.mastery.get_masteries_by_puuid(account.puuid)))
    # print((await client.champion.get_champion_rotation()))
    # print((await client.clash.get_active_players_by_puuid(account.puuid)))
    # print((await client.clash.get_tournaments()))
    # print((await client.league_exp.get_league_entries(QueueType.RANKED_SOLO_5X5, Tier.IRON, Division.IV)))
    # print((await client.league.get_challenger_league_entries_by_queue(QueueType.RANKED_SOLO_5X5)))
    # print((await client.league.get_grandmaster_league_entries_by_queue(QueueType.RANKED_SOLO_5X5)))
    # print((await client.league.get_master_league_entries_by_queue(QueueType.RANKED_SOLO_5X5)))
    # print((await client.league.get_league_entries(QueueType.RANKED_SOLO_5X5, Tier.IRON, Division.IV)))
    # print((await client.league.get_league_entries_by_puuid(account.puuid)))

    print(matches)
    print((await client.match.get_match_by_match_id(matches[0])))
    print((await client.match.get_match_timeline_by_match_id(matches[0])))


def main() -> None:
    asyncio.run(_main())