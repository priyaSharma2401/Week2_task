def evaluate_estimate(output):
    metrics = {
        "Uses_Fibonacci": any(s in output for s in ["1", "2", "3", "5", "8"]),
        "Has_Risk_Assessment": "Risk" in output,
        "Logical_Breakdown": "Breakdown" in output
    }
    score = (sum(metrics.values()) / len(metrics)) * 100
    return {"score": f"{score}%", "status": "PASS" if score >= 70 else "FAIL", "details": metrics}