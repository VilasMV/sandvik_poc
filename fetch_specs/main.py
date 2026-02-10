from scrape import scrape_truck_specs

MODEL_NAME = "TH551i"
RESOLVED_URL = "https://www.mining.sandvik/en/products/equipment/trucks/th551i-underground-truck"

# MODEL_NAME = "pro-6046"
# RESOLVED_URL = "https://www.eichertrucksandbuses.com/heavy-duty-trucks/tractor-trailer/pro-6046"

if __name__ == "__main__":
    print(f"[INFO] Model: {MODEL_NAME}")
    print(f"[INFO] URL: {RESOLVED_URL}")

    specs = scrape_truck_specs(
        url=RESOLVED_URL,
        model_name=MODEL_NAME
    )

    print("\nFinal extracted specs:")
    for k, v in specs.items():
        print(f"{k}: {v}")
