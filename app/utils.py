def format_response(pred, prob, explanation):
    return {
        "fraud": bool(pred),
        "confidence": float(prob),
        "top_features": explanation
    }