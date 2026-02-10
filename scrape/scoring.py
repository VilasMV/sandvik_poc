def score_page(html, model_name):
    text = html.lower()
    score = 0

    for token in model_name.lower().split():
        if token in text:
            score += 1

    return score


def url_bonus(url, brand, brands):
    bonus = 0
    for path in brands[brand]["product_paths"]:
        if f"/{path}/" in url:
            bonus += 2
    return bonus