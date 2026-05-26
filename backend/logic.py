def calculate_wellbeing(score):
    try:
        score_val = int(score)
        if score_val >= 8:
            return "🌟 Excellent! You are maintaining a great mind-life balance. Keep practicing your current routine!"
        elif score_val >= 5:
            return "🌿 Good, but there is room to breathe. Try to incorporate short 5-minute mindfulness breaks into your day."
        else:
            return "🛑 Take a deep breath. Your stress levels seem high. It might be time to unplug, rest, and practice a guided meditation."
    except (ValueError, TypeError):
        return "⚠️ Invalid input received. Please enter a valid number."