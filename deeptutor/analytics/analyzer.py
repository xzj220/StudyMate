"""Learning Analyzer implementation.

Analyzes learning patterns, detects knowledge gaps, and provides
personalized recommendations for improved learning outcomes.
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from collections import defaultdict
import statistics

from .models import AnalyticsData, LearningPattern, PerformanceMetrics, SubjectPerformance


class LearningAnalyzer:
    """Analyzes learning data to provide insights and recommendations."""
    
    def __init__(self):
        self.session_data: List[Dict] = []
        self.performance_history: List[PerformanceMetrics] = []
    
    def analyze_learning_pattern(self, user_id: str, time_range: Optional[int] = 30) -> LearningPattern:
        """
        Analyze learning patterns for a specific user.
        
        Args:
            user_id: Unique identifier for the user
            time_range: Number of days to analyze (default: 30)
            
        Returns:
            LearningPattern: Analysis results
        """
        # Filter data for the specified time range
        cutoff_date = datetime.now() - timedelta(days=time_range)
        relevant_sessions = [
            session for session in self.session_data
            if session.get('user_id') == user_id and 
               session.get('timestamp', datetime.min) >= cutoff_date
        ]
        
        if not relevant_sessions:
            return LearningPattern(
                user_id=user_id,
                analysis_period=time_range,
                peak_learning_hours=[],
                preferred_subjects=[],
                learning_streak=0,
                avg_session_duration=0,
                consistency_score=0.0
            )
        
        # Analyze learning hours
        hour_distribution = defaultdict(int)
        for session in relevant_sessions:
            hour = session.get('timestamp', datetime.now()).hour
            hour_distribution[hour] += 1
        
        peak_hours = sorted(hour_distribution.keys(), 
                          key=lambda x: hour_distribution[x], 
                          reverse=True)[:3]
        
        # Analyze subject preferences
        subject_counts = defaultdict(int)
        for session in relevant_sessions:
            subject = session.get('subject', 'Unknown')
            subject_counts[subject] += 1
        
        preferred_subjects = sorted(subject_counts.keys(),
                                  key=lambda x: subject_counts[x],
                                  reverse=True)[:5]
        
        # Calculate learning streak
        learning_streak = self._calculate_learning_streak(relevant_sessions)
        
        # Calculate average session duration
        durations = [session.get('duration', 0) for session in relevant_sessions]
        avg_duration = statistics.mean(durations) if durations else 0
        
        # Calculate consistency score
        consistency = self._calculate_consistency_score(relevant_sessions)
        
        return LearningPattern(
            user_id=user_id,
            analysis_period=time_range,
            peak_learning_hours=peak_hours,
            preferred_subjects=preferred_subjects,
            learning_streak=learning_streak,
            avg_session_duration=avg_duration,
            consistency_score=consistency
        )
    
    def detect_knowledge_gaps(self, user_id: str, subject: str) -> List[str]:
        """
        Detect knowledge gaps in a specific subject.
        
        Args:
            user_id: User identifier
            subject: Subject to analyze
            
        Returns:
            List of identified knowledge gaps
        """
        # Filter sessions for the specific subject
        subject_sessions = [
            session for session in self.session_data
            if session.get('user_id') == user_id and 
               session.get('subject') == subject
        ]
        
        if not subject_sessions:
            return ["No learning data available for this subject"]
        
        # Analyze performance trends
        performance_trend = self._analyze_performance_trend(subject_sessions)
        
        # Identify weak areas
        weak_areas = []
        for topic, score in performance_trend.items():
            if score < 0.6:  # Threshold for knowledge gap
                weak_areas.append(topic)
        
        return weak_areas if weak_areas else ["No significant knowledge gaps detected"]
    
    def predict_performance(self, user_id: str, subject: str, 
                          days_ahead: int = 30) -> PerformanceMetrics:
        """
        Predict future performance based on historical data.
        
        Args:
            user_id: User identifier
            subject: Subject to predict
            days_ahead: Days to predict ahead
            
        Returns:
            PerformanceMetrics: Predicted performance metrics
        """
        # Get historical performance data
        historical_data = self._get_historical_performance(user_id, subject)
        
        if not historical_data:
            return PerformanceMetrics(
                predicted_score=0.0,
                confidence_level=0.0,
                improvement_rate=0.0,
                recommended_study_hours=0
            )
        
        # Calculate trends
        scores = [data['score'] for data in historical_data]
        if len(scores) < 2:
            predicted_score = scores[0] if scores else 0.0
        else:
            # Simple linear prediction
            x = list(range(len(scores)))
            slope, intercept = self._linear_regression(x, scores)
            predicted_score = slope * (len(scores) + days_ahead) + intercept
        
        # Calculate improvement rate
        if len(scores) >= 2:
            improvement_rate = (scores[-1] - scores[0]) / len(scores)
        else:
            improvement_rate = 0.0
        
        # Calculate confidence level
        confidence = min(1.0, len(scores) / 10)  # More data = higher confidence
        
        # Recommend study hours based on predicted performance
        if predicted_score < 0.7:
            recommended_hours = 10
        elif predicted_score < 0.85:
            recommended_hours = 5
        else:
            recommended_hours = 2
        
        return PerformanceMetrics(
            predicted_score=max(0.0, min(1.0, predicted_score)),
            confidence_level=confidence,
            improvement_rate=improvement_rate,
            recommended_study_hours=recommended_hours
        )
    
    def generate_recommendations(self, user_id: str) -> List[str]:
        """
        Generate personalized learning recommendations.
        
        Args:
            user_id: User identifier
            
        Returns:
            List of personalized recommendations
        """
        recommendations = []
        
        # Analyze learning patterns
        pattern = self.analyze_learning_pattern(user_id)
        
        # Check consistency
        if pattern.consistency_score < 0.5:
            recommendations.append(
                "Try to study more consistently. Even 30 minutes daily is better than occasional long sessions."
            )
        
        # Check session duration
        if pattern.avg_session_duration < 20:
            recommendations.append(
                "Consider longer study sessions (45-60 minutes) for better knowledge retention."
            )
        
        # Check learning streak
        if pattern.learning_streak < 3:
            recommendations.append(
                "Build a learning streak by studying a little each day. Start with 3 consecutive days."
            )
        
        # Check subject diversity
        if len(pattern.preferred_subjects) < 3:
            recommendations.append(
                "Diversify your learning subjects to maintain engagement and develop well-rounded knowledge."
            )
        
        # Add general recommendations if no specific issues
        if not recommendations:
            recommendations = [
                "Great job maintaining your learning routine! Consider exploring advanced topics in your favorite subjects.",
                "Take regular breaks during study sessions to improve focus and retention.",
                "Use active recall techniques to strengthen memory retention."
            ]
        
        return recommendations
    
    def _calculate_learning_streak(self, sessions: List[Dict]) -> int:
        """Calculate the current learning streak in days."""
        if not sessions:
            return 0
        
        # Get unique study dates
        study_dates = set()
        for session in sessions:
            date = session.get('timestamp', datetime.now()).date()
            study_dates.add(date)
        
        if not study_dates:
            return 0
        
        # Sort dates
        sorted_dates = sorted(study_dates, reverse=True)
        
        # Calculate streak from most recent date
        streak = 1
        current_date = sorted_dates[0]
        
        for i in range(1, len(sorted_dates)):
            expected_previous = current_date - timedelta(days=1)
            if sorted_dates[i] == expected_previous:
                streak += 1
                current_date = sorted_dates[i]
            else:
                break
        
        return streak
    
    def _calculate_consistency_score(self, sessions: List[Dict]) -> float:
        """Calculate consistency score based on study regularity."""
        if len(sessions) < 2:
            return 0.0
        
        # Get study dates
        study_dates = []
        for session in sessions:
            date = session.get('timestamp', datetime.now()).date()
            study_dates.append(date)
        
        # Calculate gaps between study days
        unique_dates = sorted(set(study_dates))
        if len(unique_dates) < 2:
            return 0.0
        
        gaps = []
        for i in range(1, len(unique_dates)):
            gap = (unique_dates[i] - unique_dates[i-1]).days
            gaps.append(gap)
        
        # Consistency is inversely proportional to average gap
        avg_gap = statistics.mean(gaps) if gaps else 1
        consistency = 1.0 / (1.0 + avg_gap)  # Normalize to 0-1 range
        
        return min(1.0, consistency)
    
    def _analyze_performance_trend(self, sessions: List[Dict]) -> Dict[str, float]:
        """Analyze performance trends across topics."""
        topic_scores = defaultdict(list)
        
        for session in sessions:
            topic = session.get('topic', 'Unknown')
            score = session.get('score', 0.0)
            topic_scores[topic].append(score)
        
        # Calculate average score for each topic
        topic_averages = {}
        for topic, scores in topic_scores.items():
            topic_averages[topic] = statistics.mean(scores)
        
        return topic_averages
    
    def _get_historical_performance(self, user_id: str, subject: str) -> List[Dict]:
        """Get historical performance data for a user and subject."""
        return [
            session for session in self.session_data
            if session.get('user_id') == user_id and 
               session.get('subject') == subject and
               'score' in session
        ]
    
    def _linear_regression(self, x: List[float], y: List[float]) -> Tuple[float, float]:
        """Simple linear regression to find slope and intercept."""
        n = len(x)
        if n == 0:
            return 0.0, 0.0
        
        sum_x = sum(x)
        sum_y = sum(y)
        sum_xy = sum(x_i * y_i for x_i, y_i in zip(x, y))
        sum_x2 = sum(x_i ** 2 for x_i in x)
        
        denominator = n * sum_x2 - sum_x ** 2
        if denominator == 0:
            return 0.0, sum_y / n
        
        slope = (n * sum_xy - sum_x * sum_y) / denominator
        intercept = (sum_y - slope * sum_x) / n
        
        return slope, intercept
