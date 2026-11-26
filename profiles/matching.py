def one_way(seeker, other):
    # seeker ki pasand ke hisab se other ko score do (0 se 100)
    score = 0
    if seeker.pref_min_age <= other.age <= seeker.pref_max_age:
        score += 40
    if not seeker.pref_city or seeker.pref_city.lower() == other.city.lower():
        score += 30
    if not seeker.pref_education or seeker.pref_education.lower() in other.education.lower():
        score += 30
    return score


def match_score(a, b):
    # dono taraf ka average
    return round((one_way(a, b) + one_way(b, a)) / 2)