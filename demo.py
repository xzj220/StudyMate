"""
StudyMate Demo Script

This script demonstrates the key features of the StudyMate learning assistant.
Run this script to see a quick overview of the platform's capabilities.
"""

import sys
from pathlib import Path

# Add the project root to Python path
sys.path.insert(0, str(Path(__file__).parent))


def main():
    print("=" * 60)
    print("StudyMate: AI-Powered Personalized Learning Assistant")
    print("=" * 60)
    print()
    
    print("Welcome to StudyMate Demo!")
    print()
    
    # Demonstrate basic features
    print("Key Features:")
    print("  1. AI-Powered Tutoring - Get personalized explanations")
    print("  2. Knowledge Management - Organize your learning materials")
    print("  3. Study Planning - AI-generated study schedules")
    print("  4. Performance Tracking - Visual learning analytics")
    print("  5. Collaborative Tools - Group study sessions")
    print()
    
    print("Getting Started:")
    print("  1. Install dependencies: pip install -e '.[dev]'")
    print("  2. Initialize: studymate init")
    print("  3. Start server: studymate start")
    print("  4. Open browser: http://localhost:3782")
    print()
    
    print("Technical Stack:")
    print("  * Backend: FastAPI + Python 3.11+")
    print("  * Frontend: Next.js 16 + React 19")
    print("  * AI: Multi-agent architecture with RAG")
    print("  * Database: PostgreSQL + Redis")
    print("  * Vector Store: FAISS/Pinecone")
    print()
    
    print("Analytics Features:")
    print("  * Learning pattern analysis")
    print("  * Knowledge gap detection")
    print("  * Performance prediction")
    print("  * Personalized recommendations")
    print()
    
    print("Use Cases:")
    print("  * Students preparing for exams")
    print("  * Professionals learning new skills")
    print("  * Teachers creating study materials")
    print("  * Self-learners exploring new topics")
    print()
    
    print("Documentation:")
    print("  * README.md - Project overview")
    print("  * CONTRIBUTING.md - Contribution guidelines")
    print("  * docs/ - Detailed documentation")
    print()
    
    print("Contributing:")
    print("  We welcome contributions! See CONTRIBUTING.md for details.")
    print()
    
    print("=" * 60)
    print("Thank you for trying StudyMate!")
    print("=" * 60)


if __name__ == "__main__":
    main()
