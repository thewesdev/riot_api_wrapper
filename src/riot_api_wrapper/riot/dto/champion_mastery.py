from dataclasses import dataclass, field

@dataclass(frozen=True, slots=True)
class RewardConfigDto:
    rewardValue: str = ''
    rewardType: str = ''
    maximumReward: int = 0

@dataclass(frozen=True, slots=True)
class NextSeasonMilestoneDto:
    requireGradeCounts: object = None
    rewardMarks: int = 0
    bonus: bool = False
    rewardConfig: RewardConfigDto | None = None

@dataclass(frozen=True, slots=True)
class ChampionMasteryDto:
    puuid: str = ''
    championPointsUntilNextLevel: int = 0
    chestGranted: bool | None = None
    championId: int = 0
    lastPlayTime: int = 0
    championLevel: int = 0
    championPoints: int = 0
    championPointsSinceLastLevel: int = 0
    markRequiredForNextLevel: int = 0
    championSeasonMilestone: int = 0
    nextSeasonMilestone: NextSeasonMilestoneDto | None = None
    tokensEarned: int = 0
    milestoneGrades: list[str] = field(default_factory=list)