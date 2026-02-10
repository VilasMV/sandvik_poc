def validate_specs(specs):
    if specs.get("payload_kg") and specs["payload_kg"] < 1000:
        raise ValueError("Payload looks unrealistic")

    if specs.get("engine_power_kw") and specs["engine_power_kw"] < 50:
        raise ValueError("Engine power looks unrealistic")

    if specs.get("top_speed_kmph") and specs["top_speed_kmph"] > 150:
        raise ValueError("Speed looks unrealistic")

    return specs
