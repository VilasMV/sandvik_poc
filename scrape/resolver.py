from fetch import fetch_html
from scoring import score_page, url_bonus
from brand_registry import BRANDS

def resolve_model_url(brand, model_name, search_results):
    best_url = None
    best_score = -1

    for url in search_results:
        try:
            html = fetch_html(url)
        except Exception:
            continue

        score = (
            score_page(html, model_name)
            + url_bonus(url, brand, BRANDS)
        )

        if score > best_score:
            best_score = score
            best_url = url

    if not best_url or best_score < 2:
        raise Exception(
            f"Unable to confidently resolve URL for {brand} {model_name}"
        )

    return best_url
