from typing import List, Dict, Any

def score_quiz(user_answers: List[int], correct_answers: List[int]) -> Dict[str, Any]:
    score = sum(1 for ua, ca in zip(user_answers, correct_answers) if ua == ca)
    total = len(correct_answers)
    percentage = (score / total) * 100 if total > 0 else 0
    return {
        "score": score,
        "total": total,
        "percentage": percentage,
        "results": [ua == ca for ua, ca in zip(user_answers, correct_answers)]
    }
