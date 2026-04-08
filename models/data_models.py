from typing import Dict, Any, List, Optional
from datetime import datetime
from pydantic import BaseModel, Field

class UserProfile(BaseModel):
    user_id: str
    name: str
    age: int
    weight: float
    height: float
    training_years: int
    training_level: str = Field(default="新手", description="新手/中级/高级")
    injuries: List[str] = Field(default_factory=list)
    goals: List[str] = Field(default_factory=list)
    available_days: int = Field(default=3, description="每周可训练天数")
    created_at: datetime = Field(default_factory=datetime.now)

class ExerciseData(BaseModel):
    exercise_name: str
    current_1rm: float
    current_5x5_weight: float
    training_history: List[Dict[str, Any]] = Field(default_factory=list)
    personal_records: Dict[str, float] = Field(default_factory=dict)

class TrainingSession(BaseModel):
    session_id: str
    user_id: str
    date: datetime
    exercises: List[Dict[str, Any]]
    duration: int
    rpe: float
    notes: str = ""
    fatigue_level: float = Field(default=5.0, description="1-10 scale")

class TrainingPlan(BaseModel):
    plan_id: str
    user_id: str
    plan_name: str
    start_date: datetime
    end_date: datetime
    total_weeks: int
    current_week: int = 1
    phase: str = Field(default="积累期", description="积累期/强度期/峰值期")
    weekly_plans: List[Dict[str, Any]] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

class FeedbackData(BaseModel):
    feedback_id: str
    user_id: str
    session_id: str
    date: datetime
    exercise_feedback: Dict[str, Any]
    overall_rpe: float
    overall_rir: float
    recovery_status: float
    notes: str = ""

class ProgressTracking(BaseModel):
    tracking_id: str
    user_id: str
    date: datetime
    weight: float
    body_fat: Optional[float] = None
    strength_metrics: Dict[str, float]
    recovery_metrics: Dict[str, float]
    performance_notes: str = ""

class TrainingAdjustment(BaseModel):
    adjustment_id: str
    plan_id: str
    week: int
    adjustment_type: str = Field(default="强度调整", description="强度调整/容量调整/技术调整")
    adjustments: Dict[str, Any]
    reason: str
    created_at: datetime = Field(default_factory=datetime.now)
