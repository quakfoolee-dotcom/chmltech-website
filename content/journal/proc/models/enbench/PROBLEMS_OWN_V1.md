# Energy balance problems E1 to E8

All problems are at steady state. Pressures are absolute. Supply the property data you need yourself.

## E1. Water heater

Liquid water, 10.0 kg/s at 3.0 bar, is heated from 20.0 °C to 80.0 °C. There is no phase change.

Report these results:
- `duty_kW`: heat added to the water

Report the property values you used:
- `cp_mean_water_kJ_per_kgK`

## E2. Steam condenser

Dry saturated steam, 2.0 kg/s at 1.5 bar, is condensed to saturated liquid at 1.5 bar. The heat goes to cooling water, which is heated from 25.0 °C to 35.0 °C at about 1 bar.

Report these results:
- `duty_kW`: heat removed from the steam
- `T_sat_C`: condensing temperature
- `cw_flow_kg_s`: cooling water flow

Report the property values you used:
- `T_sat_C`
- `h_fg_kJ_per_kg`
- `cp_cw_kJ_per_kgK`

## E3. Waste-heat boiler

Hot air, 15.0 kg/s at about 1 atm, is cooled from 600 °C to 200 °C in a waste-heat boiler. The heat raises dry saturated steam at 10.0 bar from boiler feed water that enters as liquid at 105 °C and 10.0 bar. There are no heat losses and no blowdown.

Report these results:
- `duty_kW`: heat transferred from the air
- `steam_kg_s`: steam raised

Report the property values you used:
- `cp_mean_air_kJ_per_kgK`
- `h_sat_vapour_10bar_kJ_per_kg`
- `h_feedwater_kJ_per_kg`

## E4. Adiabatic ammonia converter bed

A gas mixture, 1000 kmol/h, with mole fractions H2 0.6475, N2 0.2158, NH3 0.0167, Ar 0.0360 and CH4 0.0840, enters an adiabatic catalyst bed at 380 °C. In the bed, 18% of the N2 reacts by N2 + 3 H2 → 2 NH3. Ar and CH4 are inert. Treat the gas as ideal (no pressure effect on enthalpy).

Report these results:
- `T_out_C`: bed outlet temperature
- `NH3_out_kmol_h`: ammonia leaving the bed
- `Q_reaction_kW`: heat released by the reaction, evaluated at 25 °C (a positive number)

Report the property values you used:
- `dHf_NH3_kJ_per_mol`

## E5. Feed-effluent exchanger

In a countercurrent exchanger, hot liquid water, 5.0 kg/s at 10.0 bar, is cooled from 150 °C to 90 °C. It heats cold liquid water, 8.0 kg/s at 10.0 bar, which enters at 40 °C. There are no heat losses and no phase change.

Report these results:
- `duty_kW`: heat transferred
- `T_cold_out_C`: cold-side outlet temperature
- `LMTD_K`: log-mean temperature difference

Report the property values you used:
- `cp_hot_mean_kJ_per_kgK`
- `cp_cold_mean_kJ_per_kgK`

## E6. Flash drum

Saturated liquid water, 5.0 kg/s at 10.0 bar, is let down adiabatically through a valve into a flash drum at 2.0 bar. Vapour and liquid leave the drum in equilibrium.

Report these results:
- `vapour_fraction`: mass fraction of the feed that flashes to vapour
- `flash_steam_kg_s`: vapour leaving the drum
- `T_drum_C`: drum temperature

Report the property values you used:
- `h_f_10bar_kJ_per_kg`
- `h_f_2bar_kJ_per_kg`
- `h_fg_2bar_kJ_per_kg`
- `T_sat_2bar_C`

## E7. Direct steam injection

Dry saturated steam, 0.50 kg/s at 5.0 bar, is injected into liquid water, 6.0 kg/s at 20 °C and 5.0 bar. The mixing is adiabatic and the outlet is at 5.0 bar.

Report these results:
- `T_out_C`: outlet temperature

Report the property values you used:
- `h_sat_vapour_5bar_kJ_per_kg`
- `cp_water_kJ_per_kgK`

## E8. Water-water exchanger

In a countercurrent exchanger, hot liquid water, 4.0 kg/s at 10.0 bar, is to be cooled from 120 °C to 60 °C. It heats cold liquid water, 2.0 kg/s at 10.0 bar, which enters at 50 °C. There are no heat losses.

Report these results:
- `duty_kW`: heat to be transferred
- `T_cold_out_C`: cold-side outlet temperature

Report the property values you used:
- `cp_water_kJ_per_kgK`
