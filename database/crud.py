from database.connection import get_connection

def create_review(text: str, source: str = "manual") -> int:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO reviews (review_text, source) VALUES (%s, %s) RETURNING id",
                (text, source)
            )
            return cursor.fetchone()['id']

def get_all_reviews() -> list:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM reviews ORDER BY created_at DESC")
            return [dict(row) for row in cursor.fetchall()]

def get_review(review_id: int) -> dict:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM reviews WHERE id = %s", (review_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

def create_analysis_result(review_id: int, sentiment: str, confidence: float, keywords: str, summary: str = "") -> int:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO analysis_results (review_id, sentiment, confidence, keywords, summary) VALUES (%s, %s, %s, %s, %s) RETURNING id",
                (review_id, sentiment, confidence, keywords, summary)
            )
            return cursor.fetchone()['id']

def get_all_analysis_results() -> list:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT a.*, r.review_text, r.source 
                FROM analysis_results a 
                JOIN reviews r ON a.review_id = r.id
            """)
            return [dict(row) for row in cursor.fetchall()]

def get_dashboard_stats() -> dict:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) as count FROM reviews")
            total_reviews = cursor.fetchone()['count']
            
            cursor.execute("SELECT COUNT(*) as count FROM analysis_results")
            analyzed_reviews = cursor.fetchone()['count']
            
            cursor.execute("SELECT sentiment, COUNT(*) as count FROM analysis_results GROUP BY sentiment")
            sentiment_dist = {row['sentiment']: row['count'] for row in cursor.fetchall()}
            
            cursor.execute("SELECT AVG(confidence) as avg FROM analysis_results")
            row = cursor.fetchone()
            avg_confidence = row['avg'] if row and row['avg'] else 0.0
            
            return {
                "total_reviews": total_reviews,
                "analyzed_reviews": analyzed_reviews,
                "sentiment_distribution": sentiment_dist,
                "average_confidence": round(float(avg_confidence), 2)
            }

def get_confidence_distribution() -> dict:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT confidence FROM analysis_results")
            rows = cursor.fetchall()
            
            dist = {"high": 0, "medium": 0, "low": 0, "very_low": 0}
            total_low = 0
            for row in rows:
                conf = float(row['confidence'])
                if conf >= 0.85:
                    dist["high"] += 1
                elif conf >= 0.70:
                    dist["medium"] += 1
                elif conf >= 0.55:
                    dist["low"] += 1
                    total_low += 1
                else:
                    dist["very_low"] += 1
                    total_low += 1
                    
            return {
                "distribution": dist,
                "total_low_confidence": total_low
            }

def get_game_stats() -> list:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            # source format: "demo:GameName:Category"
            cursor.execute("""
                SELECT r.source, a.confidence 
                FROM reviews r
                JOIN analysis_results a ON r.id = a.review_id
                WHERE r.source LIKE 'demo:%'
            """)
            rows = cursor.fetchall()
            
            games = {}
            for row in rows:
                parts = row['source'].split(':')
                if len(parts) >= 2:
                    game = parts[1]
                    if game not in games:
                        games[game] = {"total_reviews": 0, "sum_confidence": 0.0}
                    games[game]["total_reviews"] += 1
                    games[game]["sum_confidence"] += float(row['confidence'])
                    
            result = []
            for game, data in games.items():
                avg = data["sum_confidence"] / data["total_reviews"] if data["total_reviews"] > 0 else 0
                result.append({
                    "game": game,
                    "total_reviews": data["total_reviews"],
                    "average_confidence": round(avg, 2)
                })
            return result
