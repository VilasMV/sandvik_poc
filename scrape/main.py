from search import search_web
from resolver import resolve_model_url
from brand_registry import BRANDS

brand = "Sandvik"
model_name = "TH551i"

query = f'site:{BRANDS[brand]["domain"]} "{model_name}"'
search_results = search_web(query)

print("\nSearch results:")
for u in search_results:
    print(" -", u)

resolved_url = resolve_model_url(
    brand=brand,
    model_name=model_name,
    search_results=search_results
)

print("\nResolved product page:")
print(resolved_url)
