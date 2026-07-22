"""Learning Analytics Module for StudyMate.

This module provides advanced learning analytics capabilities including:
- Learning pattern analysis
- Knowledge gap detection
- Performance prediction
- Personalized recommendations
"""

from .analyzer import LearningAnalyzer
from .models import AnalyticsData, LearningPattern, PerformanceMetrics

__all__ = ["LearningAnalyzer", "AnalyticsData", "LearningPattern", "PerformanceMetrics"]
