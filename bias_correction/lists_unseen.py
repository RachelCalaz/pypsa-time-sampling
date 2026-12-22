years = [2026, 2030, 2035, 2040, 2045, 2050]

scenarios = [
    'full_model',
    'avg_2h', 'avg_8h', 'avg_24h',
    'seg_300', 'seg_183', 'seg_46', 'seg_15',
    'kmeans_300', 'kmeans_183', 'kmeans_46', 'kmeans_15',
]

types = {
    'seg': ['seg_300', 'seg_183', 'seg_46', 'seg_15'],
    'kmeans':['kmeans_300', 'kmeans_183', 'kmeans_46', 'kmeans_15'],
    'avg':['avg_2h', 'avg_8h', 'avg_24h'],
}

techs = [
    "bioenergy", "ccgt_steam", "coal", "hydro", "hydro_import",
    "load_shedding", "nuclear", "ocgt_diesel", "ocgt_gas",
    "ocgt_gas_h2_40", "ocgt_gas_h2_45", "ocgt_gas_h2_50", "ocgt_gas_h2_55",
    "ocgt_gas_h2_60", "rmippp", "sasol_coal", "sasol_gas", "solar_csp",
    "solar_pv", "solar_pv_low", "solar_pv_rooftop", "wind", "wind_low",
    "battery_1h", "battery_4h", "battery_8h", "phs",
]

gen_techs = [
    "bioenergy", "ccgt_steam", "coal", "hydro", "hydro_import",
    "load_shedding", "nuclear", "ocgt_diesel", "ocgt_gas",
    "ocgt_gas_h2_40", "ocgt_gas_h2_45", "ocgt_gas_h2_50", "ocgt_gas_h2_55",
    "ocgt_gas_h2_60", "rmippp", "sasol_coal", "sasol_gas", "solar_csp",
    "solar_pv", "solar_pv_low", "solar_pv_rooftop", "wind", "wind_low",
]


st_techs = [
    "battery_1h", "battery_4h", "battery_8h", "phs",
]

vre_techs = ['wind', 'wind_low', 'solar_pv', 'solar_pv_low', 'solar_pv_rooftop']

curt_techs = ['wind', 'wind_low', 'solar_pv', 'solar_pv_low']

vre_graph_techs = ["solar_pv", "solar_pv_low", "wind", "wind_low","battery_1h", "battery_4h", "battery_8h"]

scenario_colours = {
    'full_model': 'black',
    'avg': '#1f77b4',
    'seg': "#e42626",
    'kmeans': "#ff8c00",
}

scenario_names = {
    'full model': 'Full Model',
    'avg': 'Uniform Averaging',
    'seg': 'Segmentation',
    'kmeans': 'K-means',
}

tech_cap_order = [
    "coal", 
    "sasol_coal", 
    "nuclear",
    "ccgt_steam", 
    "ocgt_diesel", 
    "ocgt_gas",
    "ocgt_gas_h2_40", 
    "ocgt_gas_h2_45", 
    "ocgt_gas_h2_50", 
    "ocgt_gas_h2_55",
    "ocgt_gas_h2_60", 
    "sasol_gas", 
    "rmippp", 
    "hydro", 
    "hydro_import",
    "bioenergy", 
    "solar_pv", 
    "solar_pv_low", 
    "solar_pv_rooftop", 
    "solar_csp",
    "wind", 
    "wind_low",
    "battery_1h", 
    "battery_4h", 
    "battery_8h", 
    "phs",
]

tech_gen_order = [
    "coal", 
    "sasol_coal", 
    "nuclear",
    "ccgt_steam", 
    "ocgt_diesel", 
    "ocgt_gas",
    "ocgt_gas_h2_40", 
    "ocgt_gas_h2_45", 
    "ocgt_gas_h2_50", 
    "ocgt_gas_h2_55",
    "ocgt_gas_h2_60", 
    "sasol_gas", 
    "rmippp", 
    "hydro", 
    "hydro_import",
    "bioenergy", 
    "solar_pv", 
    "solar_pv_low", 
    "solar_pv_rooftop", 
    "solar_csp",
    "wind", 
    "wind_low",
    "battery_1h_discharge", 
    "battery_4h_discharge", 
    "battery_8h_discharge", 
    "phs_discharge",
]

tech_colours = {
    "load_shedding": '#21130d',
    "coal":  '#3c3c3c', 
    "sasol_coal":  '#3c3c3c', 
    "nuclear":  '#c84936',
    "ccgt_steam":  '#CCC8C8', 
    "ocgt_diesel":  '#CCC8C8', 
    "ocgt_gas":  '#CCC8C8',
    "ocgt_gas_h2_40":  '#CCC8C8', 
    "ocgt_gas_h2_45":  '#CCC8C8', 
    "ocgt_gas_h2_50":  '#CCC8C8', 
    "ocgt_gas_h2_55":  '#CCC8C8',
    "ocgt_gas_h2_60":  '#CCC8C8', 
    "sasol_gas":  '#CCC8C8', 
    "rmippp":  '#004f95', 
    "hydro":  '#004f95', 
    "hydro_import":  '#004f95',
    "bioenergy":  '#004f95', 
    "solar_pv":  '#ffbb4e', 
    "solar_pv_low":  '#ffbb4e', 
    "solar_pv_rooftop":  '#ffbb4e', 
    "solar_csp":  '#feed82',
    "wind":  '#77d1e4', 
    "wind_low":  '#77d1e4',
    "battery_1h_discharge":  '#cba3cb', 
    "battery_4h_discharge":  '#cba3cb', 
    "battery_8h_discharge":  '#cba3cb', 
    "battery_1h":  '#cba3cb', 
    "battery_4h":  '#cba3cb', 
    "battery_8h":  '#cba3cb', 
    "phs_discharge":  '#873f91',
    "phs":  '#873f91',
}

scenario_snapshots = {
    'full_model': 8760,
    'avg_2h': 4380,
    'avg_8h': 1095,
    'avg_24h': 365,
    'seg_300': 7200,
    'seg_183': 4392,
    'seg_46': 1104,
    'seg_15': 360,
    'kmeans_300': 7200,
    'kmeans_183': 4392,
    'kmeans_46': 1104,
    'kmeans_15': 360,
}