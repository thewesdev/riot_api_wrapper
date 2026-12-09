from riot_api_wrapper.riot.dto.model import DtoModel

class RewardConfigDto(DtoModel):
    reward_value: str = ''
    reward_type: str = ''
    maximum_reward: int = 0

class NextSeasonMilestoneDto(DtoModel):
    require_grade_counts: object = None
    reward_marks: int = 0
    bonus: bool = False
    reward_config: RewardConfigDto | None = None

class ChampionMasteryDto(DtoModel):
    puuid: str = ''
    champion_points_until_next_level: int = 0
    chest_granted: bool | None = None
    champion_id: int = 0
    last_play_time: int = 0
    champion_level: int = 0
    champion_points: int = 0
    champion_points_since_last_level: int = 0
    mark_required_for_next_level: int = 0
    champion_season_milestone: int = 0
    next_season_milestone: NextSeasonMilestoneDto | None = None
    tokens_rarned: int = 0
    milestone_grades: list[str] = []