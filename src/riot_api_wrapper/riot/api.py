from httpx import AsyncClient

from riot_api_wrapper.riot.enums.api_type import ApiType
from riot_api_wrapper.riot.limits import RiotApiLimits
from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.wrappers.accounts import AccountsWrapper
from riot_api_wrapper.riot.wrappers.challenges import ChallengesWrapper
from riot_api_wrapper.riot.wrappers.league import LeagueWrapper
from riot_api_wrapper.riot.wrappers.league_exp import LeagueExpWrapper
from riot_api_wrapper.riot.wrappers.mastery import MasteryWrapper
from riot_api_wrapper.riot.wrappers.champion import ChampionWrapper
from riot_api_wrapper.riot.wrappers.clash import ClashWrapper
from riot_api_wrapper.riot.wrappers.matches import MatchWrapper
from riot_api_wrapper.riot.wrappers.spectator import SpectatorWrapper
from riot_api_wrapper.riot.wrappers.status import StatusWrapper
from riot_api_wrapper.riot.wrappers.summoner import SummonerWrapper

class RiotApi:
    _ctx: RiotApiContext
    accounts: AccountsWrapper
    mastery: MasteryWrapper
    champion: ChampionWrapper

    def __init__(self, api_key: str | None, api_type: ApiType = ApiType.PERSONAL):
        client = AsyncClient()

        self._ctx = RiotApiContext(
            api_key=api_key if api_key is not None else '',
            api_type=api_type,
            limits=[RiotApiLimits(20, 1), RiotApiLimits(100, 120)] if api_type == ApiType.PERSONAL else [RiotApiLimits(500, 10), RiotApiLimits(30000, 600)],
            client=client
        )

        self.accounts = AccountsWrapper(self._ctx)
        self.mastery = MasteryWrapper(self._ctx)
        self.champion = ChampionWrapper(self._ctx)
        self.clash = ClashWrapper(self._ctx)
        self.league_exp = LeagueExpWrapper(self._ctx)
        self.league = LeagueWrapper(self._ctx)
        self.match = MatchWrapper(self._ctx)
        self.challenges = ChallengesWrapper(self._ctx)
        self.status = StatusWrapper(self._ctx)
        self.spectator = SpectatorWrapper(self._ctx)
        self.summoner = SummonerWrapper(self._ctx)
