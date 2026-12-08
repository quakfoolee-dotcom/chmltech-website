# Task: turn eight process descriptions into process flow diagrams (as data)

You are a process engineer. For each of the eight process descriptions in `narratives.json`, produce the process flow diagram (PFD) as a JSON file. A separate program will draw the diagram from your JSON, so the JSON is the deliverable.

## Rules
1. Show exactly the equipment the description names: one unit per named item of equipment. Do not add pumps, valves, instruments, utility systems or storage that the description does not name.
2. Utility streams (steam, cooling water, refrigerant, power, fuel) are not shown unless the description describes them as streams.
3. A column's condenser, reflux drum and reboiler are part of the column unless the description names them as separate equipment.
4. Anything entering from or leaving to outside the unit connects to the battery limit, written `"BL"`.
5. If the description does not tell you something you need to draw the PFD, do not guess silently. Either leave that connection out, or make a clearly stated assumption; in both cases write it in `open_questions`.
6. Give every unit a tag `<prefix>-<three digits>`, numbered from 101 in each process, using the prefix of its type below.

## Unit types and tag prefixes
| type | prefix | use for |
|---|---|---|
| tank | T | liquid storage or make-up tank |
| bin | T | solids storage |
| vessel | V | drum or vessel that is not a gas-liquid separator |
| separator | V | gas-liquid separator or flash drum |
| pump | P | pump |
| compressor | K | compressor |
| blower | K | blower or fan |
| mixer | M | mixing point or static mixer |
| splitter | X | stream split or purge split |
| heater | E | heater, one process stream |
| cooler | E | cooler or chiller, one process stream |
| condenser | E | condenser, one process stream |
| heat_exchanger | E | exchanger between two process streams |
| boiler | E | waste-heat or process-gas boiler raising steam |
| evaporator | E | evaporator |
| furnace | H | fired furnace or fired reformer |
| reactor | R | reactor, converter, fermenter or catalytic bed |
| column | C | distillation column |
| absorber | C | absorption, scrubbing or drying tower |
| stripper | C | stripping column |
| crystallizer | CR | crystallizer |
| filter | F | filter |
| centrifuge | CF | centrifuge |
| dryer | D | dryer |
| adsorber | AD | adsorption unit (PSA, TSA) |

## Output
Write one file per process, `out/P1.json` … `out/P8.json`, each exactly in this form:

```json
{
  "process": "P1",
  "units": [ {"tag": "T-101", "type": "tank", "name": "Feed tank"} ],
  "streams": [ {"id": "S1", "from": "BL", "to": "T-101", "description": "Feed"} ],
  "open_questions": [ "..." ]
}
```

Every stream has one `from` and one `to`, each a unit tag or `"BL"`. A two-stream heat exchanger has two inlet and two outlet streams. `open_questions` may be empty. Work only from `narratives.json` and this file.
