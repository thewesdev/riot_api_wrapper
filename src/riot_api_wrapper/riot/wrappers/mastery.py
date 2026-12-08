import httpx

from riot_api_wrapper.riot.context import RiotApiContext
from riot_api_wrapper.riot.enums.account_platform import AccountPlatform
from riot_api_wrapper.riot.dto.champion_mastery import ChampionMasteryDto, NextSeasonMilestoneDto, RewardConfigDto 

class MasteryWrapper:
    _base_url: str
    _headers: dict[str, str] = {"X-Riot-Token": ''}
    _platform: AccountPlatform
    _ctx: RiotApiContext

    def __init__(self, ctx: RiotApiContext, platform: AccountPlatform = AccountPlatform.BR1):
        self._ctx = ctx
        self._platform = platform
        self._base_url = f"https://{platform.value}.api.riotgames.com/lol/champion-mastery/v4"
        self._headers = {"X-Riot-Token": ctx.api_key}

    async def get_masteries_by_puuid(self, puuid: str) -> list[ChampionMasteryDto]:
        url = f"{self._base_url}/champion-masteries/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        masteries = [ChampionMasteryDto(
            puuid=mastery["puuid"],
            championPointsUntilNextLevel=mastery["championPointsUntilNextLevel"],
            chestGranted=mastery["chestGranted"] if mastery.get("chestGranted") is not None else None,
            championId=mastery["championId"],
            lastPlayTime=mastery["lastPlayTime"],
            championLevel=mastery["championLevel"],
            championPoints=mastery["championPoints"],
            championPointsSinceLastLevel=mastery["championPointsSinceLastLevel"],
            markRequiredForNextLevel=mastery["markRequiredForNextLevel"],
            championSeasonMilestone=mastery["championSeasonMilestone"],
            nextSeasonMilestone=NextSeasonMilestoneDto(
                requireGradeCounts=mastery["nextSeasonMilestone"]["requireGradeCounts"],
                rewardMarks=mastery["nextSeasonMilestone"]["rewardMarks"],
                bonus=mastery["nextSeasonMilestone"]["bonus"],
                rewardConfig=RewardConfigDto(
                    rewardValue=mastery["nextSeasonMilestone"]["rewardConfig"]["rewardValue"],
                    rewardType=mastery["nextSeasonMilestone"]["rewardConfig"]["rewardType"],
                    maximumReward=mastery["nextSeasonMilestone"]["rewardConfig"]["maximumReward"]
                ) if mastery.get("nextSeasonMilestone") and mastery["nextSeasonMilestone"].get("rewardConfig") else None
            ) if mastery.get("nextSeasonMilestone") else None,
            tokensEarned=mastery["tokensEarned"],
            milestoneGrades=mastery["milestoneGrades"]
        ) for mastery in data]

        return masteries

    async def get_mastery_by_puuid_and_champion_id(self, puuid: str, champion_id: int) -> ChampionMasteryDto:
        url = f"{self._base_url}/champion-masteries/by-puuid/{puuid}/by-champion/{champion_id}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return ChampionMasteryDto(
            puuid=data["puuid"],
            championPointsUntilNextLevel=data["championPointsUntilNextLevel"],
            chestGranted=data["chestGranted"] if data.get("chestGranted") is not None else None,
            championId=data["championId"],
            lastPlayTime=data["lastPlayTime"],
            championLevel=data["championLevel"],
            championPoints=data["championPoints"],
            championPointsSinceLastLevel=data["championPointsSinceLastLevel"],
            markRequiredForNextLevel=data["markRequiredForNextLevel"],
            championSeasonMilestone=data["championSeasonMilestone"],
            nextSeasonMilestone=NextSeasonMilestoneDto(
                requireGradeCounts=data["nextSeasonMilestone"]["requireGradeCounts"],
                rewardMarks=data["nextSeasonMilestone"]["rewardMarks"],
                bonus=data["nextSeasonMilestone"]["bonus"],
                rewardConfig=RewardConfigDto(
                    rewardValue=data["nextSeasonMilestone"]["rewardConfig"]["rewardValue"],
                    rewardType=data["nextSeasonMilestone"]["rewardConfig"]["rewardType"],
                    maximumReward=data["nextSeasonMilestone"]["rewardConfig"]["maximumReward"]
                ) if data.get("nextSeasonMilestone") and data["nextSeasonMilestone"].get("rewardConfig") else None
            ) if data.get("nextSeasonMilestone") else None,
            tokensEarned=data["tokensEarned"],
            milestoneGrades=data["milestoneGrades"]
        )

    async def get_top_champion_masteries_by_puuid(self, puuid: str, count: int = 3):
        url = f"{self._base_url}/champion-masteries/by-puuid/{puuid}/top?count={count}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        masteries = [ChampionMasteryDto(
            puuid=mastery["puuid"],
            championPointsUntilNextLevel=mastery["championPointsUntilNextLevel"],
            chestGranted=mastery["chestGranted"] if mastery.get("chestGranted") is not None else None,
            championId=mastery["championId"],
            lastPlayTime=mastery["lastPlayTime"],
            championLevel=mastery["championLevel"],
            championPoints=mastery["championPoints"],
            championPointsSinceLastLevel=mastery["championPointsSinceLastLevel"],
            markRequiredForNextLevel=mastery["markRequiredForNextLevel"],
            championSeasonMilestone=mastery["championSeasonMilestone"],
            nextSeasonMilestone=NextSeasonMilestoneDto(
                requireGradeCounts=mastery["nextSeasonMilestone"]["requireGradeCounts"],
                rewardMarks=mastery["nextSeasonMilestone"]["rewardMarks"],
                bonus=mastery["nextSeasonMilestone"]["bonus"],
                rewardConfig=RewardConfigDto(
                    rewardValue=mastery["nextSeasonMilestone"]["rewardConfig"]["rewardValue"],
                    rewardType=mastery["nextSeasonMilestone"]["rewardConfig"]["rewardType"],
                    maximumReward=mastery["nextSeasonMilestone"]["rewardConfig"]["maximumReward"]
                ) if mastery.get("nextSeasonMilestone") and mastery["nextSeasonMilestone"].get("rewardConfig") else None
            ) if mastery.get("nextSeasonMilestone") else None,
            tokensEarned=mastery["tokensEarned"],
            milestoneGrades=mastery["milestoneGrades"]
        ) for mastery in data]

        return masteries

    async def get_total_mastery_score_by_puuid(self, puuid: str):
        url = f"{self._base_url}/scores/by-puuid/{puuid}"
        res = await self._ctx.client.get(url, headers=self._headers)
        res.raise_for_status()
        data = res.json()

        return data