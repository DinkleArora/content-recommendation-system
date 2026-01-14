def recommend_content(scroll_speed, time_of_day):
    if scroll_speed == "fast":
        return "Recommended: Short entertainment content"
    elif time_of_day == "night":
        return "Recommended: Relaxing music or podcasts"
    else:
        return "Recommended: Educational content"

