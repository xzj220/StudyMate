"""Analytics API endpoints for StudyMate."""

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

from ...analytics.analyzer import LearningAnalyzer
from ...analytics.models import LearningPattern, PerformanceMetrics

router = APIRouter(prefix="/analytics", tags=["analytics"])

# Initialize analyzer
analyzer = LearningAnalyzer()


class AnalyticsRequest(BaseModel):
    """Request model for analytics endpoints."""
    user_id: str
    subject: Optional[str] = None
    time_range: Optional[int] = 30  # days


class PatternResponse(BaseModel):
    """Response model for learning pattern analysis."""
    user_id: str
    analysis_period: int
    peak_learning_hours: List[int]
    preferred_subjects: List[str]
    learning_streak: int
    avg_session_duration: float
    consistency_score: float


class PerformanceResponse(BaseModel):
    """Response model for performance prediction."""
    predicted_score: float
    confidence_level: float
    improvement_rate: float
    recommended_study_hours: int


class KnowledgeGapsResponse(BaseModel):
    """Response model for knowledge gap detection."""
    subject: str
    gaps: List[str]
    recommendations: List[str]


class RecommendationsResponse(BaseModel):
    """Response model for personalized recommendations."""
    recommendations: List[str]
    analysis_date: datetime


@router.post("/pattern", response_model=PatternResponse)
async def analyze_learning_pattern(request: AnalyticsRequest):
    """
    Analyze learning patterns for a specific user.
    
    This endpoint analyzes learning behavior patterns including:
    - Peak learning hours
    - Preferred subjects
    - Learning consistency
    - Session duration patterns
    """
    try:
        pattern = analyzer.analyze_learning_pattern(
            user_id=request.user_id,
            time_range=request.time_range
        )
        return PatternResponse(
            user_id=pattern.user_id,
            analysis_period=pattern.analysis_period,
            peak_learning_hours=pattern.peak_learning_hours,
            preferred_subjects=pattern.preferred_subjects,
            learning_streak=pattern.learning_streak,
            avg_session_duration=pattern.avg_session_duration,
            consistency_score=pattern.consistency_score
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/gaps", response_model=KnowledgeGapsResponse)
async def detect_knowledge_gaps(request: AnalyticsRequest):
    """
    Detect knowledge gaps in a specific subject.
    
    This endpoint identifies weak areas and knowledge gaps
    based on learning performance data.
    """
    if not request.subject:
        raise HTTPException(status_code=400, detail="Subject is required for gap analysis")
    
    try:
        gaps = analyzer.detect_knowledge_gaps(
            user_id=request.user_id,
            subject=request.subject
        )
        
        # Generate recommendations based on gaps
        recommendations = []
        if gaps and gaps[0] != "No learning data available for this subject":
            recommendations = [
                f"Focus on reviewing: {gap}" for gap in gaps[:3]
            ]
            recommendations.append("Consider scheduling extra practice sessions for these topics.")
        
        return KnowledgeGapsResponse(
            subject=request.subject,
            gaps=gaps,
            recommendations=recommendations
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/predict", response_model=PerformanceResponse)
async def predict_performance(request: AnalyticsRequest):
    """
    Predict future learning performance.
    
    Uses historical data to predict future performance
    and recommend study hours.
    """
    if not request.subject:
        raise HTTPException(status_code=400, detail="Subject is required for prediction")
    
    try:
        prediction = analyzer.predict_performance(
            user_id=request.user_id,
            subject=request.subject,
            days_ahead=request.time_range or 30
        )
        return PerformanceResponse(
            predicted_score=prediction.predicted_score,
            confidence_level=prediction.confidence_level,
            improvement_rate=prediction.improvement_rate,
            recommended_study_hours=prediction.recommended_study_hours
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/recommendations", response_model=RecommendationsResponse)
async def get_recommendations(request: AnalyticsRequest):
    """
    Get personalized learning recommendations.
    
    Generates tailored recommendations based on learning patterns,
    performance data, and knowledge gaps.
    """
    try:
        recommendations = analyzer.generate_recommendations(
            user_id=request.user_id
        )
        return RecommendationsResponse(
            recommendations=recommendations,
            analysis_date=datetime.now()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/dashboard/{user_id}")
async def get_analytics_dashboard(user_id: str):
    """
    Get comprehensive analytics dashboard data.
    
    Returns a complete overview of learning analytics including:
    - Learning patterns
    - Performance predictions
    - Knowledge gaps
    - Personalized recommendations
    """
    try:
        # Get learning pattern
        pattern = analyzer.analyze_learning_pattern(user_id=user_id)
        
        # Get recommendations
        recommendations = analyzer.generate_recommendations(user_id=user_id)
        
        return {
            "user_id": user_id,
            "learning_pattern": {
                "peak_hours": pattern.peak_learning_hours,
                "preferred_subjects": pattern.preferred_subjects,
                "streak": pattern.learning_streak,
                "consistency": pattern.consistency_score
            },
            "recommendations": recommendations,
            "analysis_date": datetime.now()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
