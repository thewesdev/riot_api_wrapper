import asyncio

from riot_api_wrapper.riot.enums.division import Division
from riot_api_wrapper.riot.enums.level import Level
from riot_api_wrapper.riot.enums.queue_type import QueueType
from riot_api_wrapper.riot.enums.tier import Tier
from riot_api_wrapper.riot.enums.game import Game

from .riot.enums.api_type import ApiType
from .riot.api import RiotApi

from os import getenv
from dotenv import load_dotenv

load_dotenv(override=True)

client = RiotApi(getenv("RIOT_API_KEY"), ApiType.PERSONAL)

async def _main() -> None:
    account = (await client.accounts.get_account_by_riot_id("condecalvula", "vampr"))
    tournaments = (await client.clash.get_tournaments())
    masteries = await client.mastery.get_masteries_by_puuid(account.puuid)
    matches_id = (await client.match.get_matches_by_puuid(account.puuid, count=5))
    challenger_entries = (await client.league_exp.get_league_entries(QueueType.RANKED_SOLO_5X5, Tier.CHALLENGER, Division.I))
    grandmaster_entries = (await client.league.get_grandmaster_league_entries_by_queue(QueueType.RANKED_SOLO_5X5))

    # accounts
#     print((await client.accounts.get_account_by_puuid(account.puuid)).model_dump_json(indent=2))
#     print((await client.accounts.get_region_by_game_and_puuid(account.puuid)))
#
#     # champion
#     print((await client.champion.get_champion_rotation()).model_dump_json(indent=2))
#
#     # clash
#     print((await client.clash.get_active_players_by_puuid(account.puuid)))
#     for tournament in tournaments:
#         print(tournament.model_dump_json(indent=2))
#
#     # league_exp
#     for entrie in challenger_entries:
#         print(entrie.model_dump_json(indent=2))
#
#     # league
#     for entrie in grandmaster_entries.entries:
#         print(entrie.model_dump_json(indent=2))
#
#     print(await client.league.get_league_entries_by_puuid(account.puuid))
#
#     # mastery
#     for mastery in masteries:
#         print(mastery.model_dump_json(indent=2))
#
#     print(await client.mastery.get_total_mastery_score_by_puuid(account.puuid))
#
#     # matches
#     for id in matches_id:
#         print((await client.match.get_match_by_match_id(id)).model_dump_json(indent=2))
#
#     # challenges
#     print((await client.challenges.get_challenge_configs()))
#     print((await client.challenges.get_challenge_percentiles()))
#     print(await client.challenges.get_challenge_by_challenge_id(0))
#     print(await client.challenges.get_leaderboard_by_level(0, Level.MASTER))
#     print(await client.challenges.get_challenge_percentiles_by_challenge_id(0))
#     print(await client.challenges.get_player_info_by_puuid(account.puuid))
#
#     # status
#     print(await client.status.get_platform_data())
#
#     # spectator
#     print(await client.spectator.get_current_game_info_by_puuid(account.puuid))

    # summoner
    print(await client.summoner.get_summoner_by_puuid(account.puuid))

def main() -> None:
    asyncio.run(_main())
