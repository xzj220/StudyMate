"""Data models for Learning Analytics module."""

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class PerformanceMetrics:
    """Performance prediction metrics."""
    predicted_score: float
    confidence_level: float
    improvement_rate: float
    recommended_study_hours: int


@dataclass
class LearningPattern:
    """Learning pattern analysis results."""
    user_id: str
    analysis_period: int  # days
    peak_learning_hours: List[int]
    preferred_subjects: List[str]
    learning_streak: int
    avg_session_duration: float  # minutes
    consistency_score: float  # 0-1


@dataclass
class AnalyticsData:
    """Comprehensive analytics data."""
    user_id: str
    timestamp: datetime
    subject: str
    topic: str
    score: float
    duration: int  # minutes
    session_type: str  # 'practice', 'review', 'assessment'
    metadata: Optional[dict] = None


@dataclass
class SubjectPerformance:
    """Performance metrics for a specific subject."""
    subject: str
    total_sessions: int
    average_score: float
    improvement_trend: float  # positive = improving
    time_spent: int  # total minutes
    last_studied: datetime
