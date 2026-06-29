import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")

def analyze_review_with_llm(review_text: str) -> dict:
    system_prompt = """당신은 게임 리뷰 분석 전문가입니다.
주어진 리뷰를 분석하여 다음 정보를 JSON 형식으로 반환하세요:

1. sentiment: 감성 ("긍정", "부정", "중립" 중 하나)
2. confidence: 분석 신뢰도 (0.0 ~ 1.0 사이 소수)
3. keywords: 핵심 키워드 리스트 (최대 5개의 문자열 리스트)
4. summary: 한 줄 요약 (20자 이내)

## 신뢰도(confidence) 기준 - 매우 중요!
### 높은 신뢰도 (0.85-0.95): 명확한 감성
- 확실한 칭찬만 있는 리뷰: "최고의 게임!", "강력 추천"
- 확실한 불만만 있는 리뷰: "환불했습니다", "절대 비추"

### 중간 신뢰도 (0.70-0.84): 약간의 모호함
- 조건부 평가: "X하면 재밌음", "Y 좋아하면 추천"

### 낮은 신뢰도 (0.55-0.69): 판단하기 어려움
- 장단점이 혼재: "재밌긴 한데 버그가 많아요"
- 반전이 있는 리뷰: "처음엔 좋았는데 결국 환불"

### 매우 낮은 신뢰도 (0.40-0.54): 분석 불확실
- 슬랭/약어 과다: "ㄹㅇ 갓겜 ㅋㅋ"
- 이모지만 있거나 너무 짧음

반드시 JSON 형식으로만 응답하세요. 백틱(`)을 사용하지 말고 순수 JSON 문자열만 반환하세요."""
    
    # If the key looks like a Groq key, we use Groq endpoint
    is_groq = OPENROUTER_API_KEY.startswith("gsk_")
    url = "https://api.groq.com/openai/v1/chat/completions" if is_groq else "https://openrouter.ai/api/v1/chat/completions"
    model = "llama-3.1-8b-instant" if is_groq else "google/gemini-2.0-flash-001"
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
    
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"리뷰: {review_text}"}
        ],
        "temperature": 0.1,
        "response_format": {"type": "json_object"}
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        
        content = response.json()["choices"][0]["message"]["content"]
        
        result = json.loads(content.strip())
        
        if result.get("confidence", 0) < 0.75:
            result["needs_verification"] = True
            
        return result
        
    except Exception as e:
        print(f"Error in LLM: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(e.response.text)
        return {
            "sentiment": "중립",
            "confidence": 0.5,
            "keywords": ["오류"],
            "summary": "분석 실패",
            "needs_verification": True
        }
