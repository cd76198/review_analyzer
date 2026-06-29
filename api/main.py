from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from database.crud import (
    create_review, get_all_reviews, create_analysis_result,
    get_dashboard_stats, get_confidence_distribution, get_game_stats,
    get_all_analysis_results
)
from analysis.preprocessor import preprocessor
from analysis.llm_analyzer import analyze_review_with_llm
from api.models import ReviewInput
from sample_data import get_sample_data

app = FastAPI(title="Review Analyzer API")

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/analyze")
def analyze_review(review: ReviewInput):
    clean_text = preprocessor.process(review.review_text)
    review_id = create_review(clean_text, source=review.source)
    
    result = analyze_review_with_llm(clean_text)
    
    create_analysis_result(
        review_id=review_id,
        sentiment=result.get("sentiment", "중립"),
        confidence=result.get("confidence", 0.0),
        keywords=",".join(result.get("keywords", [])),
        summary=result.get("summary", "")
    )
    
    return result

@app.post("/dev/load-demo")
def load_demo_data():
    samples = get_sample_data()
    for sample in samples:
        text = sample["content"]
        source = f"demo:{sample['game']}:{sample['category']}"
        review_id = create_review(text, source=source)
        
        result = analyze_review_with_llm(text)
        
        create_analysis_result(
            review_id=review_id,
            sentiment=result.get("sentiment", "중립"),
            confidence=result.get("confidence", 0.0),
            keywords=",".join(result.get("keywords", [])),
            summary=result.get("summary", "")
        )
    return {"status": "success", "loaded": len(samples)}

@app.get("/sample-data")
def read_sample_data():
    samples = get_sample_data()
    return {
        "total": len(samples),
        "data": samples
    }

@app.get("/stats")
def read_stats():
    return get_dashboard_stats()

@app.get("/stats/confidence-distribution")
def read_confidence_distribution():
    return get_confidence_distribution()

@app.get("/stats/games")
def read_game_stats():
    return get_game_stats()

@app.get("/reviews")
def read_reviews():
    return get_all_reviews()

@app.get("/reviews/detailed")
def read_detailed_reviews():
    return get_all_analysis_results()
