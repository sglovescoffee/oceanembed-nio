def calculate_indicators(prediction):
    """
    Illustrative thermal indicators. OHC and thermocline are not scientifically
    estimated from a complete observed vertical profile in this demo.
    """
    return {
        "sst_anomaly_c": prediction["sst_anomaly_c"],
        "marine_heatwave_index": prediction["marine_heatwave_index"],
        "marine_heatwave_signal": prediction["marine_heatwave_signal"],
        "cyclone_ocean_risk": prediction["cyclone_ocean_risk"],
        "ecosystem_risk": prediction["ecosystem_risk"],
        "upper_ocean_heat_content": None,
        "thermocline_depth_m": None,
        "note": "OHC and thermocline depth require a validated multi-depth temperature/salinity profile; not calculated by this baseline."
    }
