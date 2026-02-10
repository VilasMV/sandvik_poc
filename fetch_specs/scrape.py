from fetch import fetch_html
from prune_html import prune_html
from llm_normalize import normalize_with_llm
from validate import validate_specs


def scrape_truck_specs(url: str, model_name: str) -> dict:
    html = fetch_html(url)

    pruned = prune_html(html)

    specs = normalize_with_llm(
        pruned_html=pruned,
        model_name=model_name
    )

    return validate_specs(specs)
