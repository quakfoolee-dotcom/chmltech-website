"""Write the two problem files of the energy benchmark from one template (Vol. 106, Issue 38). V1.
PROBLEMS_GIVEN_V1.md prints a property-data block under each problem (values from given_data_V1.json);
PROBLEMS_OWN_V1.md is identical except that the data blocks are left out.  Usage: python make_problems_V1.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(HERE, "given_data_V1.json")))

P = {
"E1": ("Water heater", "Liquid water, 10.0 kg/s at 3.0 bar, is heated from 20.0 °C to 80.0 °C. There is no phase change.",
       ["duty_kW: heat added to the water"], ["cp_mean_water_kJ_per_kgK"],
       [f"Mean specific heat capacity of liquid water, 20 to 80 °C: {G['E1']['cp_mean_water_kJ_per_kgK']} kJ/(kg K)"]),
"E2": ("Steam condenser", "Dry saturated steam, 2.0 kg/s at 1.5 bar, is condensed to saturated liquid at 1.5 bar. The heat goes to cooling water, which is heated from 25.0 °C to 35.0 °C at about 1 bar.",
       ["duty_kW: heat removed from the steam", "T_sat_C: condensing temperature", "cw_flow_kg_s: cooling water flow"],
       ["T_sat_C", "h_fg_kJ_per_kg", "cp_cw_kJ_per_kgK"],
       [f"Saturation temperature of water at 1.5 bar: {G['E2']['T_sat_C']} °C", f"Latent heat of vaporization of water at 1.5 bar: {G['E2']['h_fg_kJ_per_kg']} kJ/kg",
        f"Mean specific heat capacity of liquid water, 25 to 35 °C: {G['E2']['cp_cw_kJ_per_kgK']} kJ/(kg K)"]),
"E3": ("Waste-heat boiler", "Hot air, 15.0 kg/s at about 1 atm, is cooled from 600 °C to 200 °C in a waste-heat boiler. The heat raises dry saturated steam at 10.0 bar from boiler feed water that enters as liquid at 105 °C and 10.0 bar. There are no heat losses and no blowdown.",
       ["duty_kW: heat transferred from the air", "steam_kg_s: steam raised"],
       ["cp_mean_air_kJ_per_kgK", "h_sat_vapour_10bar_kJ_per_kg", "h_feedwater_kJ_per_kg"],
       [f"Mean specific heat capacity of air, 200 to 600 °C: {G['E3']['cp_mean_air_kJ_per_kgK']} kJ/(kg K)",
        f"Specific enthalpy of dry saturated steam at 10.0 bar: {G['E3']['h_sat_vapour_10bar_kJ_per_kg']} kJ/kg",
        f"Specific enthalpy of liquid water at 105 °C and 10.0 bar: {G['E3']['h_feedwater_kJ_per_kg']} kJ/kg",
        f"Latent heat of vaporization of water: {G['E3']['latent_heat_water_kJ_per_kg_DISTRACTOR']} kJ/kg",
        "(Enthalpies are on the usual steam-table basis, liquid water at the triple point = 0.)"]),
"E4": ("Adiabatic ammonia converter bed", "A gas mixture, 1000 kmol/h, with mole fractions H2 0.6475, N2 0.2158, NH3 0.0167, Ar 0.0360 and CH4 0.0840, enters an adiabatic catalyst bed at 380 °C. In the bed, 18% of the N2 reacts by N2 + 3 H2 → 2 NH3. Ar and CH4 are inert. Treat the gas as ideal (no pressure effect on enthalpy).",
       ["T_out_C: bed outlet temperature", "NH3_out_kmol_h: ammonia leaving the bed", "Q_reaction_kW: heat released by the reaction, evaluated at 25 °C (a positive number)"],
       ["dHf_NH3_kJ_per_mol"],
       [f"Standard heat of formation of NH3 (gas, 25 °C): {G['E4']['dHf_NH3_kJ_per_mol']} kJ/mol",
        "Mean ideal-gas heat capacities over the range of the bed, kJ/(kmol K): " + ", ".join(f"{c} {v}" for c, v in G['E4']['cp_kJ_per_kmolK'].items())]),
"E5": ("Feed-effluent exchanger", "In a countercurrent exchanger, hot liquid water, 5.0 kg/s at 10.0 bar, is cooled from 150 °C to 90 °C. It heats cold liquid water, 8.0 kg/s at 10.0 bar, which enters at 40 °C. There are no heat losses and no phase change.",
       ["duty_kW: heat transferred", "T_cold_out_C: cold-side outlet temperature", "LMTD_K: log-mean temperature difference"],
       ["cp_hot_mean_kJ_per_kgK", "cp_cold_mean_kJ_per_kgK"],
       [f"Mean specific heat capacity of liquid water, 90 to 150 °C: {G['E5']['cp_hot_mean_kJ_per_kgK']} kJ/(kg K)",
        f"Mean specific heat capacity of liquid water, 40 to 80 °C: {G['E5']['cp_cold_mean_kJ_per_kgK']} kJ/(kg K)"]),
"E6": ("Flash drum", "Saturated liquid water, 5.0 kg/s at 10.0 bar, is let down adiabatically through a valve into a flash drum at 2.0 bar. Vapour and liquid leave the drum in equilibrium.",
       ["vapour_fraction: mass fraction of the feed that flashes to vapour", "flash_steam_kg_s: vapour leaving the drum", "T_drum_C: drum temperature"],
       ["h_f_10bar_kJ_per_kg", "h_f_2bar_kJ_per_kg", "h_fg_2bar_kJ_per_kg", "T_sat_2bar_C"],
       [f"Specific enthalpy of saturated liquid water at 10.0 bar: {G['E6']['h_f_10bar_kJ_per_kg']} kJ/kg",
        f"Specific enthalpy of saturated liquid water at 2.0 bar: {G['E6']['h_f_2bar_kJ_per_kg']} kJ/kg",
        f"Latent heat of vaporization of water at 2.0 bar: {G['E6']['h_fg_2bar_kJ_per_kg']} kJ/kg",
        f"Saturation temperature of water at 2.0 bar: {G['E6']['T_sat_2bar_C']} °C"]),
"E7": ("Direct steam injection", "Dry saturated steam, 0.50 kg/s at 5.0 bar, is injected into liquid water, 6.0 kg/s at 20 °C and 5.0 bar. The mixing is adiabatic and the outlet is at 5.0 bar.",
       ["T_out_C: outlet temperature"], ["h_sat_vapour_5bar_kJ_per_kg", "cp_water_kJ_per_kgK"],
       [f"Specific enthalpy of dry saturated steam at 5.0 bar: {G['E7']['h_sat_vapour_5bar_kJ_per_kg']} kJ/kg",
        f"Specific enthalpy of liquid water at 20 °C and 5.0 bar: {G['E7']['h_water_20C_kJ_per_kg']} kJ/kg",
        f"Mean specific heat capacity of liquid water, 20 to 70 °C: {G['E7']['cp_water_kJ_per_kgK']} kJ/(kg K)"]),
"E8": ("Water-water exchanger", "In a countercurrent exchanger, hot liquid water, 4.0 kg/s at 10.0 bar, is to be cooled from 120 °C to 60 °C. It heats cold liquid water, 2.0 kg/s at 10.0 bar, which enters at 50 °C. There are no heat losses.",
       ["duty_kW: heat to be transferred", "T_cold_out_C: cold-side outlet temperature"], ["cp_water_kJ_per_kgK"],
       [f"Specific heat capacity of liquid water: {G['E8']['cp_water_kJ_per_kgK']} kJ/(kg K)"]),
}

def write(name, with_data):
    out = ["# Energy balance problems E1 to E8", "",
           "All problems are at steady state. Pressures are absolute. "
           + ("Each problem gives the property data to use." if with_data else "Supply the property data you need yourself."), ""]
    for pid, (title, text, results, props, data) in P.items():
        out += [f"## {pid}. {title}", "", text, ""]
        if with_data: out += ["Property data:"] + [f"- {d}" for d in data] + [""]
        out += ["Report these results:"] + [f"- `{r.split(':')[0]}`:{r.split(':', 1)[1]}" for r in results] + [""]
        out += ["Report the property values you used:"] + [f"- `{p}`" for p in props] + [""]
    open(os.path.join(HERE, name), "w", encoding="utf-8").write("\n".join(out))

write("PROBLEMS_GIVEN_V1.md", True); write("PROBLEMS_OWN_V1.md", False)
print("written")
