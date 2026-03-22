def decide(actions, predictions=None):
    """
    Enhanced AI decision engine that can incorporate ML predictions
    """
    if predictions and predictions.get('confidence', 0) > 80:
        # Use ML-optimized actions if confidence is high
        return actions
    
    # Simple rule-based decisions (fallback)
    return actions

def analyze_trends(history):
    """Analyze historical trends for better decisions"""
    if len(history) < 5:
        return None
    
    recent = history[-5:]
    trends = {
        'moisture_trend': sum([h['sensor']['moisture'] for h in recent]) / len(recent),
        'temp_trend': sum([h['sensor']['temperature'] for h in recent]) / len(recent),
        'health_trend': sum([h['predictions']['plant_health'] for h in recent if h['predictions']]) / len(recent)
    }
    return trends