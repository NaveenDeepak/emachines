# Changelog

All notable changes to `emachines` will be documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
Versioning follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- **Winding connections (`actuator.wiring`, sheet ACT-190):** `coil_groups` splits each phase of a tooth-coil winding
  into runs of adjacent coils; `wiring_layout` chooses the order of each phase's groups, the crossover directions,
  the stator's orientation, the phase-to-pad assignment and the star point so the loose wires behind the stack pile
  up least (two bundles of the 6-strand wire for the example), and `wiring_drawing` draws it for the winder and the
  assembler. Each soldered lead joint (`SPLICE_D` × `LEAD_JOINT_L`) stands in its Ø4.5 hole in the carrier plate (`LEAD_HOLE`), so the lead leaves it straight for the pad, and the star point (`SPLICE_D` × `SPLICE_L`) lies radially behind the coil ends, all under thin-wall PVDF heat-shrink 2:1; only the three 1 mm² PTFE leads go through the carrier
  plate into the pads. The parts list gains the leads, the joint sleeves and solder, and the stator step says
  how to orient the stator.
- **Room behind the stack for the connections:** `stacked_assembly(lead_layers=2)` keeps the carrier plate clear of
  `lead_layers` light-wall PTFE-sleeved wire bundles and of the soldered joints (`SPLICE_D`) behind the coil ends, and keeps the
  tube's collar low enough for one sleeved bundle beside it, with a check for each (and for the stack's pressure on
  the collar on its real contact width, `COLLAR_EDGE`, with a sharp outer edge and an undercut called out on the
  carrier sheet): the example's plate moves 1.6 mm back (115.6 mm long), the stator rise is 19.5 K of 20. `ACTUATOR_SHEETS` now lists the stack-up (ACT-180) and the
  connection sheet (ACT-190).

- **O-ring at the bulkhead joint:** the bulkhead's Ø76 k5 spigot (ACT-130) carries an O-ring 73 × 1 (ISO 3601-1,
  NBR 70, always stretched 1.2–2.8 %) in a Ø74.46 h8 × 1.5 groove that starts 0.5 mm beyond the gear housing bore's
  1 × 15° lead-in; an outer lip Ø76/Ø72 carries the spigot 1.1 mm on towards the gears (0.4 mm short of the planets
  and the ring gear) as the gear-side land. Squeeze 10.9–28.7 %, fill 79 %. Face B stays metal to metal with thermal
  compound, so the heat path and the stator temperature rise are unchanged. New checks for squeeze, fill, stretch,
  both lands and the lip's clearance; the ring gear's retaining compound is wiped out of the bore beyond the ring, and
  the gear grease must suit NBR.

- **Gear grease in the actuator build:** the assembly sequence greases the gear unit (ring teeth and planets before
  the bulkhead closes it, the rest on the sun teeth) and records the motor's no-load turning torque at the mesh check;
  the actuator parts list carries the grease. `ActuatorDesign.T_rated_with_drag` and a datasheet row give the
  continuous torque with an estimated grease and seal drag (`GREASE_DRAG`, 0.05 N·m at the motor: 8.2 N·m for the example),
  provisional until measured.
- **Gear grease NLGI 0** in place of the semi-fluid NLGI 00 (`lubrication_advice`): it stays in the meshes better in a
  sealed unit; the planet bearings are packed with it before the planets go on their pins, and it is worked into
  each mesh by hand at assembly. Same fill (about 35 % of the free volume); no part changes.
- **Grease kept in the gear unit:** the thermal compound covers the whole of the bulkhead's face round its screw
  holes (heat path and seal); a flexible anaerobic flange sealant fills the retainer's 0.02–0.05 mm gap to the
  housing; the gear sheets name the output bearing's sealed UU version; the planet pins are pressed with retaining
  compound. The ACT-100 notes take their item numbers from the parts list.
- Second review: the no-load drag run moves to after the controller is fitted and run in, followed by a leak check
  at the bulkhead joint and the retainer; the retainer's sealant bead runs outside the bearing's outer ring and round
  every screw hole, with activator on the anodised faces; the gear unit's parts list gains the flange sealant and the
  planet pins' retaining compound (kept off the raceway); the output bearing is RB2508UUC0 everywhere.
  The sun offset chain takes the C0 clearance as 0 to +0.015 mm (was ≤ 0.010).

### Fixed
- **Stator carrier CAD:** the thermistor lead hole was cut mirrored (x +16.5 in the assembly frame); it is now under the
  board's thermistor header (x +16.5 seen from the rear, −16.5 in the CAD), as ACT-170 shows. A test checks it.
- **Radial screw positions** are dimensioned from the faces their mating parts seat on, with inspection entries:
  carrier screws 5.00 ±0.05 from face C on ACT-130 and from B on ACT-170; rear cover screws 3.75 ±0.05 from the joint
  ring on ACT-170 and from the spigot's end face on ACT-150 (worst-case offset of hole to thread 0.10).
- **ACT-110:** the rear bearing seat reads H6, as on ACT-170 and in the design.
- **Magnet bond line** (new `MAGNET_BOND_LINE` = 0.075 mm, 0.05–0.10): it is non-magnetic, so it counts as part of
  the motor model's 0.50 mm gap; the mechanical gap between the magnets and the teeth is 0.425 mm. The air-gap chain
  gains the bond line (0.325 mm worst case against the 0.25 limit) and the assembly and stator sheets state both gaps.
  The rotor cup's seat and the magnets are unchanged.
- **Motor shaft (ACT-140):** the rear journal is k5 only under the rear bearing and its ring; behind it (new
  `REAR_RELIEF`) it is Ø10 −0.05/−0.15, so the inner ring slides on instead of being pressed over 29 mm.

### Changed

- **Bought motor controller in the electronics bay** (`MOTEUS_X1`, `stacked_assembly(controller=...)`): the mjbots
  moteus-x1 sits on four Ø6 × 3.5 spacers with ISO 7045 M3 × 8 screws in blind holes in the carrier plate, its MA600
  encoder 1.75 mm from the magnet (about 92 mT). The bay bore is Ø78 for the board's corners; the radial carrier screws
  tap into the plate and move to 0/90/180/270°, clear of the board's holes. The phase leads come through three Ø4 holes
  under the pads C, B, A. The rear space grows from 10 to 12 mm (example: Ø89 × 114.0 mm, 2290 g). The rear cover
  gets a raised land with an insulating gap pad over the MOSFETs and a Ø10 cable exit with a strain-relief grommet at
  the connector edge; the separate encoder PCB, its M2 screws and shims leave the parts list. New checks cover the
  board's corners, spacers, screw heads and parts against the bay, the plate and the cover, the screws' thread, the
  lead holes and the thermal land.
- **Design review of the controller fit:** the board screws are tapped through the plate (the longest ends 0.2 mm
  inside it); the rear cover's spigot seats on the carrier's joint ring, and a dispensed insulating thermal gel
  replaces the pad, with a new stack-up chain for its bond line (0.55 to 1.45 mm worst case); the controller's loss
  (3 W, estimated) is in the heat path, and the motor housing and stator carrier move to EN AW-6063 T6 (about
  200 W/(m·K)), so the stator seat stays at 18.8 K against 20 K; the stator's sensor is a 10 kΩ NTC, whose leads come
  through a Ø3 hole under the board's thermistor header; ACT-170 gives the board holes a position tolerance and
  dimensions the bay and the joint ring; the encoder magnet is N35SH.

### Fixed

- PG-150's data table gives the real plate screw count (2), and its tapped-hole callout wraps clear of the table.
- The ring is pressed in with anaerobic retaining compound and no split dowels: the aluminium housing grows off the
  steel ring's interference when warm, and the dowel holes would have to go through the ring's nitrided skin. A new
  check compares the compound joint's torque (`RING_COMPOUND_SHEAR`, 10 N/mm²) with the ring's reaction torque.
- Sheet text falls back to fonts that carry the counterbore (⌴) and countersink (⌵) symbols, with a stand-in where no
  installed font has them, so they no longer print as empty boxes.
- The actuator parts list has a line for the thermal compound in the heat path's two joints (face B and the carrier spigot).
- **Gears at module 0.5 at least** (`ACTUATOR_GEAR_OPTIONS`: `m_min` 0.5, ISO 54 series I only): module 0.25 teeth are
  thinner than any case depth and few shops hob or grind them. The example actuator is now 17/61/139 × m 0.5, b 8,
  i 9.18, HK0808 planet bearings (static safety 4.0 at the peak, was 2.0), Ø89 × 112.0 mm, 2292 g.
- `case_depth` scales with the module and the tip width below module 2 (CHD at most 0.4 m and about half the tip
  width; NHD up to 0.5 m), so the case never hardens a fine tooth through: 0.10–0.15 mm on the m 0.5 sun.
- The sun's relief neck leaves room for a Ø20 grinding wheel (`GRIND_WHEEL_D`), so the teeth can be ground to class 6;
  the input bearing moves back to make room.
- The stack-up's sun runout link takes the sun sheet's ISO 1328 F_rT, and ACT-140's runout frame shows the same value.
- Cover screws: when the next standard length would run past the tapped depth, the shorter one is used with a deeper
  counterbore.
- The circlip grooves are cut in the CAD: DIN 471 on the motor shaft and the planet pins, DIN 472 in the stator carrier.
- `StackedAssembly.mass("shaft")` counts everything behind the sun teeth less the stub the gear unit counts: the flange,
  spigot and land (about 73 g) were in neither.
- Drawing texts: PG-150 lists the plate screws and the output dowel holes; ACT-130's input bearing seat takes the
  design's fit (H6) everywhere and the hard anodise is masked on the spigot and the bearing seat; ACT-170's rim bore is
  masked; ACT-140 dimensions the neck and states the preloaded bearing arrangement; PG-160's cover spigot fit follows
  the design; PG-180's assembly note matches the seated plate; MOT-150 says where the phase resistance is measured.

### Added
- **Assembly tools** (`actuator.tools`, page "Actuator Assembly Tools"): the stator centring fixture (`stator_fixture`:
  arbor, slit sleeve expanding in the bearing seat, collet bell on the stator's outside diameter, both on 7/24 cones),
  the magnet positioning jig (`magnet_jig`: an aluminium comb with a fin in each gap) and the rotor insertion fixture
  (`rotor_fixture`: a barrel on the carrier's spigot guides the cup, a jack screw holds it against the magnets' pull, a
  drive screw presses the journal in), sized and checked from the actuator's own dimensions; `insertion_clashes` follows
  the rotor on its way in; `tool_solids` and `tool_clashes` check them on the parts they hold, `tool_drawings` draws
  TOOL-100 to TOOL-210 and `save_tools` writes the drawings and STEP files. `fixture_chain` puts the fixture's own
  errors into the stack-up. The assembly steps name the tools; `StepRenderer` takes other `parts` to draw.
- **Iron loss in the continuous rating**: `SPMMotor.iron_loss(n)`; `MotorCharacteristic.iron_loss`, `loss_torque`
  and `heat`; `ActuatorDesign.motor_net_torque` (rated torque less drag and iron loss at the rated motor speed) sets
  `T_rated`, and `ActuatorDesign.heat` (copper at the current for torque plus losses, plus iron) feeds the heat path.
  The example actuator now uses a 24-slot, 22-pole low-loss motor sized at 4 A/mm² (`J_rated=4e6`, `rank_by="loss"`):
  8.5 N·m continuous up to 200 rpm, stator 19.5 K and PCB plate 11.7 K over the gear unit with thermal compound in
  the two joints (`H_CONTACT_PASTE`), Ø89 × 105.7 mm, 2062 g from the drawn parts (bought parts and screws excluded;
  the search's estimate, `ActuatorDesign.mass`, gives 1577 g and is low by about 480 g). The same actuator with the
  previous 42-slot, 44-pole motor weighs 1533 g on the drawn-parts basis.
- `motor_candidates` designs each ratio's motor with a margin (`margin`, 1.08) on the rated torque for its iron loss and drag.
- `ActuatorDesign.T_joint` (what a face output's bolts and dowels pass on): `T_peak` is now the lowest of motor, gears
  and output joint, and `ActuatorDesign.current_limit` the motor current for the design peak at standstill (no iron loss or drag); the
  datasheet and the assembly sheet state it when the motor could drive more (24.6 A for the example, 29.2 N·m).
- **Preloaded shaft bearings**: the input bearing in the bulkhead locates the motor shaft (its inner ring on a new
  collar), and the rear outer ring floats `REAR_GAP` behind its shoulder, so the wave spring preloads both bearings
  through the shaft. The axial chains run from the input bearing's shoulder; a new chain keeps the rear outer ring off
  its shoulder (it replaces the shaft axial play chain). Shaft lengths from the collar ±0.02, housing rear face to the
  bearing shoulder ±0.03. Shaft shoulders on the bearings' inner rings stay within d_a max (checked), clear of the
  seals and shields.
- The sun offset chain gains the output bearing's outer ring in its seat, the carrier's seat in the inner ring and the
  overhang lever of the sun beyond the input bearing. Chains of eccentricities only now add them as random-direction
  vectors (`RADIAL_RSS`, matching `monte_carlo`). The sun's offset is judged statistically (0.049 against 0.0625 mm);
  the worst case (0.095) is over the limit, so the assembly sequence checks the built unit's meshes:
  backlash and turning torque at `MESH_CHECK_POSITIONS` output positions, no tight spot over `TIGHT_SPOT_RATIO`.
- Face output: the carrier end is ground at assembly to the inner ring's measured width, which stands 0.001…0.005 proud
  (`FACE_PROUD`), so the plate seats on the carrier end and cannot dish; this replaces the plate bending check.
- Carrier screws sit far enough from the can's rear face for their countersinks (`CSK_M3`), which the CAD now cuts,
  with checks for those and the rear cover screws' countersinks.
- Design review fixes (ACT-100): host cover screws are ISO 4762 (`ISO4762_HEADS`) sized so their counterbores lie
  inside the motor bore (`PlanetaryRequirements.cover_screw_r_max`); radial carrier and rear-cover screws are ISO
  10642 countersunk flush; the face output has two plate screws, dowels standing proud into the customer's part,
  a pilot clear of the countersinks, and a check for hole spacing; a new
  stack-up chain for the sun's offset to the carrier, with the bulkhead spigot k5 and the input bearing seat H6;
  `PlanetaryRequirements.K_gamma` (1.25 in the actuator, since neither sun nor carrier floats); planet pins pressed
  R7 (`iso286_limits` gains R7); the input bearing goes onto the shaft first;
  a cable grommet in the rear cover and 3 × M2 PCB screws.
- **Off-the-shelf planet and output bearings**: `ComponentInputs.planet_bearing='drawn_cup'` puts a catalogue drawn
  cup (ISO 3245 HK, `DRAWN_CUP_HK`, INA ratings) in each planet: pressed into a plain N6 bore, running on a hardened
  h6 pin, as wide as the planet at most, with a static check at the peak pin load (`PLANET_FS_MIN` 2.0, peak from
  `output_peak_torque`). The pin size is then the cup's, so `gears.design.evaluate` rates the gears with the face load
  factor the pin's slope gives, and `design_planetary` starts the face widths at the narrowest cup. The actuator uses
  it: HK0606 in 6 mm planets (68,000 h, f_s 2.3 at the peak) instead of a non-catalogue K 6 × 9 × 5 cage.
- The actuator's assumed output loads are now 300 N radial, 180 N axial and 6 N·m tilting (60 % of before; no field
  data yet), so the output bearing is an RB2508 (6,500 h, f_s 4.2) instead of an RB3010. Output bolts may be property
  class 10.9 (`gears.housing.BOLT_GRADES`) where 8.8 cannot hold the service torque on a small bolt circle: 4 × M3
  10.9 on Ø19.5 here, with the two dowels for the peak. The example actuator is 1 mm shorter and about 75 g lighter.
- ISO 286 N6 holes in `gears.manufacturing.iso286_limits`.

### Changed
- `GearboxCharacteristic.mass` now includes the output plate (or flange), the bearing retainer and the output bearing;
  they were left out, so the actuator's mass was about 160 g low.
- The rear bearing's wave spring is the catalogue 18 × 26 × 2.0 washer (`actuator.assembly.WAVE_SPRINGS`,
  `wave_spring`): about 31 N at the 0.8 mm working height (was "≈ 50 N"), modelled and checked at its real inner
  diameter (Ø19.3, was Ø23).

- **Running clearance check**: `actuator.assembly.running_clearances` measures, on the 3D model, the smallest gap
  between every pair of parts that move against each other (motor speed, carrier speed, each planet, fixed) and lists
  those under `RUNNING_CLEAR` (0.3 mm); `retaining_ring_solids` adds the DIN 471/472 rings at their fitted envelope
  (`gears.housing.retaining_ring`, `DIN471_RING`, `DIN472_RING`), and the actuator tests run the check. It found three
  contacts on the example actuator, now designed out:
  - the planet pins and their rings stood 1 mm into the bulkhead: an annular recess in the bulkhead's spigot face
    (Ø29.4–Ø53.6 × 1.5 here), with checks for the axial gap and the spigot left under it;
    the standalone gear unit's cover had the same contact and gets the same recess (`cover["pin_recess"]`);
  - the planets' faces ran on the step behind the ring gear: the gear housing's bore beyond the ring clears the planet
    tip circle by `PLANET_TIP_CLEAR` (0.5 mm), and the ring's press-in stop keeps at least 0.3 mm (check "ring stop");
  - the rear bearing's DIN 471 shaft ring reached the 61800's outer ring, the wave spring and the DIN 472 bore ring:
    the layout now takes the smallest bearing whose rings clear by `RUNNING_CLEAR` (a 6000 here), with a check.
  The actuator's length is unchanged.
- **Output load rating**: `gears.housing.output_load_rating` gives the radial load, axial load and tilting moment a
  face output (crossed-roller bearing) carries, each alone, for the required life at the carrier speed and static
  safety 2, with the equivalent-load limits for combined loads, the design loads' use of them, and what the output
  joint carries (torque, clamp force, moment at which the face opens). `ActuatorDesign.datasheet()` lists the three
  limits for a face output. The example actuator: 1392 N radial, 2969 N axial or 41.8 N·m tilting, 5000 h at 260 rpm.
- **Margin on the radial stack-up chains**: the stator carrier's rear bearing seat runs within 0.01 of its spigot
  (was 0.02), the bulkhead's input bearing seat is coaxial to the can bore within Ø0.01 (was Ø0.02), the rotor cup's
  magnet seat runs within 0.01 of its hub bore (was 0.02, rotor cup sheet of `motors.spm_design`), and the cup sits on
  the shaft spigot m6/H7 (`cup_fit`, was k6). The bearing offset drops from 0.0310 to 0.0210 mm (limit 0.0311), the
  rotor eccentricity from 0.0492 to 0.0422 mm RSS (limit 0.050); the stack-up tests hold both margins.
- **Integrated actuator**: the stacked actuator no longer bolts a standalone gear unit to a standalone motor; it
  takes only the parts it needs from each. `PlanetaryRequirements.cover="host"` designs the gear unit without a cover,
  input seal or cover screws: its input bearing is sealed on both sides (2RS) and sits in the host's wall. In the
  actuator that wall is the motor housing's front wall, now a **bulkhead**: a g6 spigot into the gear housing's ring
  seat bore centres it, the input bearing sits in an H7 seat machined in one setting with the can bore (coaxial
  Ø0.01), and ISO 7380 button-head screws from the rotor side hold it. The dowel pins go away. The rotor cup is held
  by countersunk screws (ISO 10642, `rotor_screws="countersunk"`), flush with its end disc. The assembly gets a step
  for the input bearing (twelve steps), and the stack-up's bearing alignment chain shrinks to three links.
- **Smaller face output**: `PlanetaryRequirements.face_ring="inner"` puts the carrier's output ring inside the planet
  pin holes, on a THK RB crossed-roller bearing (`CROSSED_ROLLER_BEARINGS_RB`), with a 2 mm housing lip in front of
  the carrier plate (`FACE_LIP`); the smallest bearing that meets the life, static safety and bolt checks is chosen.
  The actuator uses it by default (`ACTUATOR_GEAR_OPTIONS`).
- For the example actuator: 91.6 mm long instead of 105.3 mm, 1590 g instead of 1839 g; output bearing RB3010
  (30 × 55 × 10) instead of RA6008, L10h 19,300 h, static safety 6.3.
- **Lighter planet carrier**: `ComponentInputs.carrier_plate="min"` makes the plate only as large as the pins need
  (pin circle + pin + two walls) instead of just inside the ring's teeth, and `carrier_pockets=True` (single carrier)
  mills pockets into it from the planet side between the pins, leaving a boss round each pin, an arm to the hub and a
  web on the output side, with checks for the arm stress and the planets' thrust face. The housing bore round the
  plate keeps its size. The actuator uses both: carrier Ø69 → Ø54 and 266 g → 113 g; the actuator weighs 1428 g.
- **Mounting interfaces** for a face output. Fixed side: tapped holes in the gear housing's output end face between
  the retainer and the OD (8 × M3 on Ø79 for the example), the link centred on the housing OD (h7); where the
  retainer covers the whole face, the screws pass through it between its own screws. Rotating side: the output
  joint now also holds the peak torque (`PlanetaryRequirements.output_peak_torque`, set by the actuator): two
  dowels on the output bolt circle take what the bolts' friction does not. Checks for thread walls, drill depth and
  both joints' torque; CAD, housing and output plate sheets follow. The carrier pockets show in the sections.
### Changed (integrated actuator)
- The stator carrier's spigot fits the can bore m6/H7 (was k6) and the shaft's cup spigot runout is 0.010 (was 0.02),
  so the shorter bearing span keeps the bearing alignment and eccentricity chains inside their limits.
- **Face output** for the planetary gear unit (`output="face"` in `PlanetaryRequirements`): the carrier itself is the
  output, on one thin **crossed-roller bearing** (THK RA series, `CROSSED_ROLLER_BEARINGS`) round an output ring on
  the carrier, so the output face sits close to the housing's front face, the way frameless robot-joint actuators
  are built. The inner ring is clamped by a new **output plate** (PG-180) held by four countersunk screws, with the
  output bolts tapped into the carrier through it; the outer ring is clamped into an H7 seat by a new **bearing
  retainer** (PG-190, `retainer_drawing`) with a 0.5 mm labyrinth to the plate. The bearing is sized for the output's
  radial and axial force and a new tilting moment (`output_moment`): equivalent load, L10h at the rated speed and
  static safety f_s ≥ 2, with checks for the shoulders, the bolts' friction torque and the retainer screws. The
  nose, the two small output bearings, their spacer and retaining ring and the output seal go away. CAD, housing,
  carrier, plate and retainer sheets, the assembly sheet, parts lists and inspection notes follow; the flange and
  shaft outputs are unchanged.
- The stacked actuator uses the face output by default (`ACTUATOR_GEAR_OPTIONS`), sized for assumed output loads of
  500 N radial, 300 N axial and 10 N·m tilting. For the example actuator the length drops from 122.8 to 105.3 mm.
### Changed
- The motor of the stacked actuator is turned round: the rotor cup's closed end faces the gear unit and its open side
  the controller, so the winding's phase leads go straight back to the controller board, which also carries the
  encoder chip facing a magnet in the shaft's rear end. The stator now sits on a new **stator carrier** (ACT-170,
  `actuator.parts.carrier_drawing`): plate with three lead holes and the collar, stator tube with the rear bearing's
  web at its front end, spigot pressed into the housing's can bore (k6/H7) and held by radial screws, and a rim for
  the electronics bay and the rear cover. The motor housing is the front wall and the can. The clamp ring sits on
  the stack's front face; the rear bearing goes in from the rear into an H6 seat against a front shoulder, held by
  the wave spring and DIN 472 ring behind it. `stacked_assembly` adds `carrier` and `thermal` (conduction from the
  stator through the carrier and can into the gear unit) with checks for the cup's open end to the carrier plate,
  the rotor screw heads to the front wall, the lead holes, the rear cover against the carrier and the PCB, the
  carrier screws in shear and the two temperature rises. The CAD, section, sub-assembly and part sheets, parts
  lists, assembly steps (now eleven) and inspection plans follow. The tolerance stack-up (now sheet ACT-180) is
  rebuilt for the new layout with datum B on the carrier: eleven chains, with new ones for the rotor screw heads,
  the cup to the carrier plate and the encoder magnet to chip; all pass.
### Fixed
- Two parts could not be assembled as drawn. **Carrier:** the output flange was cut on the hub, so the output bearings,
  spacer, retaining ring and seal had no free end to go on from. The flange is now its own part (`flange`, sheet
  `gears.flange_drawing`), pressed cold onto a spigot at the hub end (`gears.select_press_fit`, H6/s5 for the example)
  with retaining compound; `design_housing` checks the press fit alone against K_A·T_c, with the compound against
  S·K_A·T_c, and the bore stress (`FLANGE_SIGMA_ALLOW`). `segments(..., "flange")`, `part_mass`/`part_inertia`
  ("flange"), the CAD part, the assembly section, the parts list and the review sheet include it; `drawings_of` and
  `drawn_parts` leave it out for a shaft output. **Motor shaft:** the sun is cut on the shaft and the rotor flange
  closes the other end, so both shaft bearings must go on over the teeth, which the 8 mm bores could not. New
  `ComponentInputs.bearings_over_sun` (set by the actuator's gear options): the journals become the smallest standard
  bearing bore above the sun's tip (10 mm, 61800 bearings, in the example), the teeth are shaped into a relief
  groove in front of the journal (checked against the room to the cover bearing), and the stack-up reads the
  bearing data by designation (`actuator.BEARING_DATA`). The assembly steps say how the teeth pass the bearings.

### Added
- `drafting.inspection`: inspection plans for part sheets. `inspection_plan` turns each characteristic a sheet
  recorded into an `Inspection` (limits read from the text: ISO 286 fits, ± and +/− tolerances, ISO 2768-m,
  geometrical tolerances, roughness, gear data; class C/M/G; an instrument that meets the rule of ten, rows that
  can't are flagged; procedure; sampling). `PROCEDURES` are 13 step-by-step measuring procedures.
  `inspection_sheet` is an A3 sheet with the part's drawing number: characteristics, datum set-ups, the
  procedures used and the measurement requirements (20 °C, calibration, ISO 14253-1, non-conforming parts).
  `write_inspection_record` writes the record form (CSV, readings per part). `actuator.parts.inspection_sheets`
  (with `part_datums`) and `motors.spm_design.motor_inspection_sheets` (with `motor_datums`) give one per part;
  the actuator `release` and the motor `save_drawings` write them with their record forms.
- `emachines.actuator.assembly`: the stacked actuator as a buildable assembly, for an actuator with a designed
  outer-rotor motor. `stacked_assembly` lays out the parts that join the motor to the gear unit: a motor housing
  (front wall on the gear unit's cover held by its lengthened cover screws, can, and a stator tube with the stator
  seat, collar and rear bearing seat), a steel clamp ring with four ISO 10642 M2.5 screws that clamps the stator
  stack against the collar and retains the rear bearing (friction torque checked against the motor's peak torque),
  a motor shaft (sun pinion, journal, rotor flange inside the cup, spigot,
  encoder magnet pocket), the rear bearing that locates the shaft (the cover bearing floats), the rear cover and
  the encoder, and checks every running clearance. `assembly_solids`, `part_solid`, `save_step` and
  `render_actuator` build the STEP model (gear unit, motor active parts, new parts); `assembled_mass` weighs the
  parts. `actuator_drawing` is the A3 assembly sheet ACT-100: section A–A, detail Y of the rear support at 2:1 with
  its fits, actuator data, parts list by sub-assembly (gear unit, stator, rotor), assembly notes;
  `stator_drawing` (ACT-110) and `rotor_drawing` (ACT-120) are the sub-assembly sheets with their parts lists
  (`stator_parts`, `rotor_parts`), fits, torques and checks. `release` writes the actuator, gear unit and motor sets
  with their STEP files. `MotorCharacteristic.from_spm` now keeps the designed motor (`spm`).
- `actuator.process`: the assembly sequence. `assembly_steps` gives the ten steps (stator sub-assembly, rotor
  sub-assembly, final assembly) with this design's fits, torques and checks; `StepRenderer` draws each step before
  and after from the STEP model, cut away, with a depth buffer. The actuator API notebook moves from `04_api` to
  `08_api`.
- `actuator.parts`: a drawing for each part the actuator layer makes. `housing_drawing` (ACT-130, motor housing),
  `shaft_drawing` (ACT-140, motor shaft with the sun teeth and their data), `rear_cover_drawing` (ACT-150) and
  `clamp_ring_drawing` (ACT-160) are A3 sheets at 2:1 with the assembly's fits as ISO 286 limits, datums, geometric
  tolerances, part data and a first-article inspection list (`fig.fai`). `part_drawings` returns all four;
  `release` writes them with their inspection lists, and the sub-assembly sheets list them by number.
- `actuator.stackup`: tolerance stack-up of the stacked actuator from the tolerances on its part sheets. `stackup`
  builds ten chains (rotor eccentricity, smallest air gap, alignment of the two shaft bearings, stator clamping,
  rear bearing seat, axial magnet centring, three running clearances, shaft axial play), each evaluated worst case
  and RSS and turned into `Check`s; `stackup_markdown` and `stackup_drawing` (sheet ACT-170) report them, and
  `release` adds both; `chain_markdown` and `plot_chain` explain one chain, and the notebook documents every chain.
  The actuator API notebook moves to `08_api`, the assembly process to `07_assembly_process`.
- Stacked assembly, from the stack-up: the motor housing is pinned to the gear unit's cover (2 × ISO 8734 Ø3 m6,
  holes reamed at assembly with both bearing seats on a mandrel); the stator stack stands 0.2 mm beyond the tube end
  so the clamp ring always bears on it (clamp screws 0.3 N·m, ring bending checked); the rear bearing sits on a rear
  shoulder in the web, held by a wave spring and the DIN 472 ring, and no longer touches the clamp ring. Assembly
  steps 3 and 4 swap (bearing before clamp ring).
- `gears.drawing`: `_asm_section(stub=...)` and `_asm_housing(cover_screw=...)` so the actuator sheet can draw the
  gear unit with its own motor shaft and cover screws.
- `winding.WindingPattern`: connections and parallel paths. `paths()` gives the series order of each parallel
  path with identical path EMFs (neighbouring coils when that balances, otherwise coils of equal EMF phasor shared
  out), `valid_parallel_paths()` lists the path counts that balance, `check()` reports `paths_ok` and
  `valid_paths`, and the builders refuse a path count that would drive circulating currents. `slot_table()`,
  `coil_span()` and `coil_emf()` describe the coil sides and coils. `draw_developed` / `plot_developed` draw the
  developed winding diagram: closed hexagonal coil loops, phases red, yellow, blue (`PHASE_COLOURS`), every series
  jumper on its own track, path starts on the phase bus and path ends on the star bus.
- `motors.spm_design.drawing`: the winding sheet `winding_drawing` (MOT-150), built from the design's winding
  pattern: developed diagram, coil connection table per parallel path, a slot section with the coil sides, slot
  liner and phase separator, winding data (wire, fill, wire length, phase resistance, current density) and
  insulation, leads, temperature sensor and test requirements. `select_wire` picks an IEC 60317 enamelled wire
  (strands in hand, grade 2 overall diameter) that matches the model's copper area within 5 % and the skin depth at
  the no-load frequency; `lead_size` sizes the phase leads. `save_drawings` writes six sheets. Section B–B of the
  motor sheet no longer letters the coils; `coil_letters` is removed.
- `motors.spm_design.cad` and `motors.spm_design.drawing`: CAD and the drawing set of a motor design, for outer and
  inner rotors. `lamination_outline` (true stator lamination contour) and `magnet_outline` need only numpy;
  `RotorCup` / `rotor_cup` size the rotor carrier (cup with magnet stop shoulder, end disc, hub and bolt circle; or a
  sleeve for an inner rotor) with mass and inertia. With CadQuery, `motor_solids` (stator stack, coil envelopes,
  magnets, rotor cup), `motor_assembly`, `save_step` and `render_motor`. Five A3 sheets numbered by `motor_info`:
  `motor_drawing` (assembly, MOT-100), `stator_drawing` (stator core with stack-level tolerances, MOT-110),
  `lamination_drawing` (one lamination with laminate-level tolerances, grade and coating, MOT-120), `magnet_drawing`
  (radii, chord, thickness, chamfers, grade, NiCuNi coating, polarity, MOT-130) and `rotor_drawing` (fits, runouts,
  C45E, Zn-Ni, balancing, MOT-140); `lamination_dxf` and `save_drawings`. The API notebook moves from `08_api` to
  `11_api`.
- `emachines.drafting`: the drawing and CAD tools shared by every emachines drawing, moved out of `gears` so the
  motor and actuator drawings can use them. `drafting.sheet`: `Sheet` (A3 at true size), `scale_for`, `table`,
  `notes`, `title_block`, `revolved`, `diam`, `axial`, `DrawingInfo` and `Revision`; `drafting.export`:
  `sheet_to_dxf`, `fai_list`, `write_fai`; `drafting.cad`: `prism`, `cyl`, `turned`, `ring_of_holes`, `cut_away`,
  `render_solids` (now with a `colours` palette) and `has_cadquery`. The gear drawings, STEP files and renders are
  unchanged (`gears.DrawingInfo` is `drafting.DrawingInfo` with the planetary set's defaults).
- `emachines.actuator` (phase 1a of the motor + planetary actuator work): couples a fixed motor and a single-stage
  planetary into an actuator, stacked layout, SI units at the interface.
  - `MotorCharacteristic`: a motor from datasheet numbers (kv, kt, currents, voltage, envelope, mass, inertia), with
    the estimated fields listed.
  - `GearboxCharacteristic.from_planetary`: ratio, rated and static peak torque capacity, forward and backward
    efficiency (`mesh_efficiency`, `planetary_efficiency`), inertia at the sun, mass, carrier backlash
    (`carrier_backlash`) and envelope from a `gears.PlanetaryDesign` and its housing.
  - `DutyCycle`: RMS, peak and Miner-equivalent torque of an output duty cycle.
  - `StackedLayout`, `ActuatorRequirements`, `evaluate_actuator` → `ActuatorDesign` with the actuator datasheet and checks.
  - `design_actuator`: transmission search for a fixed motor with the envelope OD as a hard limit; `od_sweep`;
    `report_markdown`. Worked example against the CubeMars AK70-9 V3.0 KV60 output (motor envelope estimated).
- `gears.efficiency` (phase 1b): load-dependent efficiency of a ring-fixed planetary stage.
  `stage_efficiency` uses Ohlendorf's loss factor from the real addendum contact ratios and Schlenk's mean flank
  friction (ISO/TR 14179-2) from load, sum velocity, curvature, lubricant and roughness, plus an optional drag
  torque at the sun; `efficiency_map` on a torque × speed grid; `Lubricant` and `LUBRICANTS`.
- `gears.part_inertia` and `gears.input_inertia` (phase 1b): polar inertia of each part from its true outline or
  turned segments, and the stage inertia referred to the sun.
- `emachines.motors.spm_design` (phase 1c-i): analytical design template for surface-magnet motors with tooth-coil
  windings, outer or inner rotor, SI units.
  - `SPMRequirements` (torque, speed, DC voltage, envelope, magnet, lamination, current and flux-density limits),
    `Lamination` and `LAMINATIONS` (typical NO20 and M270-35A Bertotti coefficients).
  - `radial_build`: `mec.SPMGeometry` from the outside diameter with tooth, yokes and magnet sized for their flux
    densities; `carter_factor`, `gap_flux_density`, `slot_area`; `equivalent_stator` so resistance and inductance
    come from `inductance`.
  - `SPMMotor` (`motor`): one designed motor with ψm, kt, R, Ls, rated and peak current, masses, rotor inertia
    and checks; `max_torque` (torque–speed envelope with field weakening), `operating_point`, `losses`,
    `efficiency`, `datasheet`.
  - `evaluate_spm` (`performance`): builds an `SPMMotor` from a geometry and the turns per coil.
  - `design_spm`: search over slot/pole, magnet thickness, tooth depth (and split ratio for an inner rotor), with
    the stack length and turns solved per candidate. Worked example for the AK70-9 motor duty.
- `motors.spm_design.spm_mec` (phase 1c-ii): `mec_model` builds the `mec.SPMMotorMEC` of an `SPMMotor` and
  `solve_spm_mec` returns an `SPMMECResult` (flux linkage, Ld, Lq, peak torque with saturation, and the model
  for further solves). It is the only part of `spm_design` that uses `emachines.mec`.
- `motors.spm_design.verify` (phase 1c-ii): `mec_check` checks a design with `solve_spm_mec` (flux linkage,
  incremental Ld/Lq, peak torque with cross-saturation) and returns correction factors and a trusted flag;
  `design_spm_verified` runs the analytical search, checks the shortlist and feeds the median corrections back
  until the shortlist is trusted (`VerifiedSearch`, `TOL`). `Lamination.bh` / `permeability` give the MEC its
  B–H curve; `evaluate_spm`, `size_candidate` and `design_spm` take `corrections`.
- `actuator.MotorCharacteristic.from_spm` (phase 1c-ii): DC-equivalent of a designed motor. `design_actuator`
  takes a fixed `MotorCharacteristic` or `SPMMotor`, or an `SPMRequirements` template to search the motor and
  the gearbox together (`motor_candidates`, optional MEC verification).
### Changed
- `actuator.stackup`: each link has its place on the section (`Link.at`) and eccentricities are marked `radial`;
  `plot_chain_section` draws a chain on section A–A with numbered links that match the table (`chain_markdown`, now
  numbered) and the bars of `plot_chain`; `monte_carlo` and `mc_range` cross-check every chain with random
  assemblies, eccentricities added as vectors. The stack-up notebook shows the picture and the Monte Carlo range
  for each chain and explains how to verify the stack-up, on paper and on parts.
- Rotor eccentricity within limit: a fixture centres the stator stack on the rear bearing seat while the
  retaining compound cures (`stacked_assembly(stator_seat="e7")`, with checks that the seat clearance lets the
  stack reach the centre and stays fillable), the rotor cup is pressed cold onto the spigot with k6/H7
  (`cup_fit="k6"`), and the rotor cup's magnet seat runout is 0.02. `stackup` uses the fixture's links when
  `tube["fixture"]` is set; all ten chains of the example now pass. Sheets, parts lists and assembly steps follow.
  `gears.manufacturing.iso286_limits` adds the e and f shaft classes.
- `WindingPattern` builders refuse a parallel path count that the winding symmetry can't balance (unequal path
  EMFs), listing the valid counts; before, any count that divided the coils was accepted.
- `actuator.GearboxCharacteristic` uses `stage_efficiency` and `input_inertia` (was the tooth-count estimate and an
  annulus approximation) and gains `efficiency_at`, `lubricant` and `drag_torque_in`.
  `ActuatorRequirements.mu` is replaced by `lubricant` and `gearbox_drag`.
### Deprecated
- `motors.pmsm.SPM` is renamed `TorqueSpeedProfile` and now handles IPM machines too: a new optional `lq`
  (defaults to `ld`, so SPM results are unchanged) adds the reluctance torque and the q-axis voltage, and the
  constant-torque region runs at the MTPA angle (new `mtpa_angle`, 0° for SPM) before flux weakening. `SPM` still
  works and warns.

## [0.7.0] — 2026-12-13
### Upgrading from 0.6.0 (breaking)
- Python 3.10 or newer is required (was 3.9), and `matplotlib` is now a required dependency.
- Iron loss: the Modified Steinmetz model is removed (`modified_steinmetz`, `fit_modified_steinmetz` and the
  `"Modified Steinmetz"` option of `fit_loss_model`). Use `steinmetz` or `bertotti`.
- Iron loss: `fit_bertotti` keeps k_a ≥ 0, so fitted Bertotti coefficients differ from 0.6.0 for most grades.
  `SteelGrade.loss_at` raises `ValueError` for a frequency or flux density outside the measured data instead
  of returning an extrapolated value.
- Magnets: `MagnetData.plot_JH()` is removed; plot `MagnetData.H`, `.B` and `.J` yourself after
  `calculate_JH()`. `calculate_JH()` raises if `Hcj` looks like kA/m (it wants A/m; use
  `MagnetData.from_grade`) and warns above `T_max`.
- Winding: `get_basic_params` no longer returns `winding_type`, `coil_pitch_full` or the `is_*` flags.
  `winding_factor_sos` numbers harmonics in mechanical order (the fundamental is ν = P/2).
  `build_coil_matrix(layers=1, w=...)` needs an odd coil span `w` and an even slot count; see
  `get_valid_coil_spans(Q, P, layers=1)`.
- MEC: the solver API is rewritten (see *Changed (breaking)* below).

### Added
- `plot_network(model, theta, sector=...)`: draws the `SPMMotorMEC` network over the cross-section (nodes,
  flux branches, air-gap and leakage permeances, tip-overhang nodes and branches), shown on the motor page.
- `SPMGeometry(slot_shape="parallel_tooth" | "parallel_slot")`: parallel-sided teeth with tapered slots (the
  default, as before) or parallel-sided slots with tapered teeth (rectangular wire, hairpins). `tooth_width(r)`,
  `slot_width(r)`, `b_s` and `r_slot_top` give the shape. `SPMMotorMEC` splits a tapered tooth into iron
  segments at their own width and uses the local slot width for slot leakage; `plot_cross_section` draws
  tapered teeth and coils that fill the slot.
- `MEC.linearized_inductance(x, windings, method="incremental" | "frozen")`: exact inductance matrix of the
  circuit linearised at an operating point, $L = N^T J^{-1} N$ from the Newton Jacobian, for windings on flux
  branches and on permeances. One sparse factorisation for any number of windings.
- Conductor-level model in `SPMMotorMEC`: `conductors()`, `connection_matrix()`,
  `conductor_inductance_matrix(theta)`, `conductor_shares(theta)` and `inductance_sweep(thetas)` (phase
  inductance matrix over rotor position). Each conductor in each slot position is its own winding, referred to
  the stator back surface. New page `mec/07_conductors.ipynb` with layer-per-phase concentric (hairpin-style)
  windings, 48 and 32 slots / 4 poles, and parallel paths per pole pair.
- `plot_cross_section` draws each slot position's conductors centred in the slot, with a phase legend.
- `SPMGeometry(slot_shape="tapered", taper=t)`: slots between parallel teeth (`t=1`) and parallel slots (`t=0`);
  the slot takes the share `t` of the slot-pitch growth with radius, as `t` in `SlotGeometry.semi_closed`.
  Slot-leakage strips now use μ0·L·∫dh/b over the strip instead of the width at its middle.
- `RectangularBars(width, height, per_slot, gap, top)` and `SPMMotorMEC(..., bars=...)`: fixed-size rectangular
  conductors stacked by depth (the extra slot width is air), next to the default copper spread evenly over the slot
  area. `SPMMotorMEC.copper_fraction(depth)`; `plot_cross_section(..., bars=...)` draws each bar.
- `SPMMotorMEC(tip_model="overhang")`, the new default: each tooth tip is the part above the body plus two
  saturable overhangs (`TL[i]`, `TR[i]`), fed by the magnet pieces facing them (`facing_part`) and joined to the
  body by steel branches of the tip's thickness; tip leakage runs between the overhangs. `tip_model="lumped"`
  keeps the one-node tip of earlier versions.
- `emachines.mec.fe_reference`: a 2-D nonlinear magnetostatic FE model of an `SPMGeometry` (gmsh + scikit-fem,
  optional extra `pip install "emachines[fe]"`), `SPMFieldModel` with flux linkages, tooth flux density and dq
  inductances in the MEC's own conventions, as a validation reference. New page `mec/08_fe_reference.ipynb` with
  the saliency-against-tooth-flux-density sweep (stored in `nbs/mec/data/fe_saliency_sweep.csv`).

### Fixed
- `MAGNET_LIBRARY` has the 18 high-temperature NdFeB grades again (SH, UH and EH series, Arnold Magnetics
  values as in 0.6.0). They were dropped by accident when the module moved to notebooks; the library has 43
  grades and a test guards them.
- `build_coil_matrix(layers=1)` returned a layout that can't be wound for q = 1/2 combinations (12s/8p, 18s/12p,
  24s/16p, 6s/4p and 44 others): every conductor was a go side, and `winding_factor_sos` then reported kw1 = 1.0.
  When the phase belts don't pair into coils, the single layer is now built from every other coil of a
  double-layer winding with an odd span (alternate teeth wound for w = 1), the best balanced one by kw1. 12s/8p
  gives kw1 = 0.866 again, as in 0.6.0, and `design_windings` lists the single-layer candidate. Every even-Q
  valid combination now has a buildable, balanced single layer; odd Q still can't be wound single-layer.
- Concentrated single-layer windings (q ≤ 1/2) are tooth coils on alternate teeth again, as in 0.6.0, instead of
  long-pitch phase belts: 12s/20p gives kw1 = 0.5 (was 1.0) and 12s/22p 0.259 (was 0.966). 12s/10p is unchanged.
- Single-layer windings take a coil span: `build_coil_matrix(Q, P, layers=1, w=...)` with odd `w` (Q even) is
  every other coil of the double layer with that span, so `w=1` gives tooth coils and longer spans give
  long-pitch coils, both for the same machine (12s/20p: `w=1` kw1 0.5, `w=3` kw1 1.0). The default single
  layer (no `w`) is tooth coils for q ≤ 1/2 and the phase belts otherwise. `get_valid_coil_spans(Q, P,
  layers=1)` lists the usable spans and `design_windings` lists each single-layer option. Passing an even
  `w` with `layers=1` now raises `ValueError` (it used to be ignored).
- `SPMMotorMEC` overstated the saturation saliency of surface-magnet motors: the tutorial motor (12 slots,
  10 poles) gave L_q/L_d = 2.3 at open circuit, where a 2-D FE model gives 1.07. With one node per tooth tip the
  tips could not saturate, so all of the magnets' saturation fell on the d axis. With saturable overhangs the MEC
  gives 1.14, and it follows the FE saliency as the tooth flux density rises (1.8 at 1.8 T). This changes the
  default results of every saturated `SPMMotorMEC`; pass `tip_model="lumped"` for the old ones.
- `WindingPattern.custom` refuses a winding that puts two phases into the same slot position (it used to add
  them up silently, so an unbuildable winding could be analysed).
- Phase windings in `SPMMotorMEC` are now built from the conductor cuts (slot-body leakage below the conductor
  and the yoke under its slot). Results are unchanged for tooth-coil windings; double-layer windings with one
  coil over another now satisfy Ampère's law slot by slot (their inductances change by a few per cent).
- `SPMMotorMEC` now honours `WindingPattern.parallel_paths`: each coil counts with turns/a (it was a× too much
  flux linkage and a²× too much inductance with a parallel paths).
- `SPMMotorMEC` spreads a coil's turns along the tooth by copper area, as the inductance module does, not by
  depth. In a tapered slot this put too few turns where the slot is wide; slot-body leakage was about 13 % low
  (now 51 vs 52 µH in the example).
- `emachines.mec.motor`: `SPMGeometry` and `SPMMotorMEC` build the MEC of a surface-magnet motor from its
  geometry and a `WindingPattern`, for an **inner or an outer rotor** (`rotor="inner" | "outer"`). One radial
  build measured from the air-gap radius describes both; the network (rotor iron, magnet pieces, an air-gap
  permeance per tooth/piece pair, teeth with coil turns, yoke, tip and magnet leakage) is the same for both.
  Coils that span several teeth (distributed windings) link each enclosed tooth. `sweep()` returns a
  `MotorSweep` with flux linkage, back-EMF, harmonics, co-energy and tooth flux density; `plot_cross_section()`
  draws either topology. Re-exported from `emachines.mec`.
- `SPMMotorMEC.inductance_matrix`, `dq_inductances`, `d_axis_angle`, `abc_currents`: incremental phase and
  d/q inductances at any rotor angle, open circuit by default (magnets in place), checked against the
  inductance module and against λ = ∂W'/∂i.
- `inductance_matrix` and `dq_inductances` take `method="incremental" | "apparent" | "frozen"` (frozen
  permeability); `flux_linkage_dq` returns (λ_d, λ_q) at any current.
- `SPMMotorMEC` models slot leakage across the slot body: `slot_layers` (default 3) splits each tooth beside
  the slot into layers with a leakage permeance across the slot at each, and spreads each coil's turns along
  the tooth by the depth of its sides. Within about 15 % of the inductance module's slot-body part; slot
  opening (tip to tip) leakage as before. `slot_layers=0` gives the plain tooth.
- `SPMMotorMEC` puts air pieces on the rotor surface between magnet poles, so q-axis flux has a path there;
  with linear iron L_d ≈ L_q for distributed windings too (L_q was about 30 % low).

### Fixed
- `SPMMotorMEC` default fringing reach is 2·g/r_g (was one magnetic gap, as in the tutorial), with 20 pieces
  per magnet. The long reach let magnet pieces under a slot opening bridge neighbouring tooth tips, which
  about doubled the phase inductance; back-EMF changes by about 3 %.
- MEC tutorial: the tooth-coil sign now follows the right-hand rule (out side clockwise → flux toward the
  centre). The earlier sign negated every phase flux linkage; magnitudes and all conclusions are unchanged.

### Changed (breaking)
- `emachines.mec`: the MEC solver is rewritten on the scaled mesh/nodal formulation of Horvath, Pekarek &
  Sudhoff (IEEE TEC 2018). Nonlinear iron is modelled by flux branches (`add_flux_branch` with `Segment`s,
  KVL equations, flux unknowns); air gaps, leakage and magnets by linear permeances (`add_permeance`, KCL
  equations, node-potential unknowns). Moving parts only change permeance values (`set_permeance`), so the
  circuit is never rebuilt with rotor position; a permeance may be exactly zero. Per-unit scaling
  (B_base, A_base, P_base) keeps the Jacobian condition number around 10¹–10³ instead of ~10¹⁶. Newton uses
  the exact incremental reluctance, sparse solves, warm starts (`solve(x0=...)`) and winding currents
  (`solve(currents=...)`). The previous `add_mesh_branch` / `add_reluctance_branch` / `add_nodal_branch`
  API and `BranchType` are removed: its Jacobian was diagonal-only (wrong for coupled meshes) and nodal
  branches were never solved.
- `MECSolution` adds `B_segments`, `node_potentials`, `coenergy`, `step`, `history`, `condition`,
  `condition_unscaled` and `x`; `flux`/`mmf`/`B` raise `KeyError` for unknown elements. `phi_mesh` and
  `phi_nodal` are removed.
### Fixed
- `SplinePermeabilityModel` returned μ₀·H/B (about μ₀²/μ) instead of μ = B/H. It now interpolates H(B)
  with a monotone PCHIP, extends above the data with slope μ₀ (full saturation) instead of a constant μ,
  and exposes `H(B)` and an exact `energy_density(B)`.
### Added
- `PermeabilityModel.energy_density(B)` (∫H dB, numerical by default, exact for linear and spline models).

### Added (gears)
### Added
- `emachines.gears.helical` — single-stage external helical gear pair, from requirements to a
  manufacturing package (mm, N, MPa). `geometry`: `HelicalGear` (normal/transverse module and
  pressure angle, base helix, lead, axial pitch, virtual tooth count, transverse spur equivalent with
  exact root form diameter), pair centre distance and shift sum, helix angle for a centre distance,
  `helical_mesh_check` (ε_α, ε_β, ε_γ, active profile, interference, clearance), span W_k in the normal
  plane and dimension over balls. `layout`: tooth counts, helix angle by design priority
  ('quiet', 'balanced', 'low_thrust'), Niemann / ISO TR 4467 shift split, `HelicalPair` with tidy centre
  distance, tip shortening, speeds and tooth forces. `rating`: ISO 6336 contact and bending with Z_H(β_b),
  Z_ε(ε_β), Z_β, Y_β, Y_ε(ε_αn), helical K_v and K_Hα, form factors on the virtual gear, static peak check.
  `components`: hub joints with axial force (key + retaining ring, press fit, adhesive, pinion cut on the
  shaft), bearing reactions with the axial moment, deep groove ball bearing selection (C_req, L10h),
  shaft minimum diameter and deflection, housing axis tolerances (ISO/TR 10064-3). `manufacturing`:
  ISO 1328-1 tolerances, backlash → normal thickness allowances, ISO 1340 data tables with hand and lead,
  transverse DXF outline and CAD twist angle. `design`: `design_helical_pair(HelicalRequirements)`, application profiles
  (`APPLICATIONS`, `requirements_for`: industrial, uniform, moderate/heavy shock, vehicle, servo, tool) and
  `write_package` (report, data tables, parts list, component dimensions, layout SVG, DXF, drawings).
  `drawing`: `gear_drawing` / `save_drawings`, A3 part drawings of pinion and gear (views, datums, fits,
  ISO 1340 gear data table, notes, title block) as PDF/SVG. `inspection`: ISO 1328-1 elemental deviations and
  `class_table`/`achieved_class`, process signatures (`PROCESSES`: ground, hobbed, shaped, hobbed + case
  hardened), `simulate_measurement`, `evaluate_measurement` (mean-line evaluation, class per parameter,
  diagnosis from flank sign patterns) and gear-tester charts: profile/helix traces, pitch and runout,
  flank topography and magnified tooth overlay.
### Fixed
- Slot-leakage notebook: the "layers rotated pole by pole" variant of the EP 2 237 392 B1 winding
  overfilled some slot positions and cannot be built; the example now shows why and checks the fill.

### Added
- `emachines.gears.drawing` — A3 drawings of a planetary design (ISO 128 / ISO 2203 / ISO 1101):
  `assembly_drawing` (view with the planets in mesh, true section A–A with item balloons, parts
  list), `gear_drawing` for sun (bored, or cut on the input shaft), planet and ring (views,
  ISO 286 limits, run-out tolerances, gear data table, enlarged tooth detail with the active
  profile), `pin_drawing` (seat, raceway, DIN 471 groove) and `carrier_drawing` (pin-hole
  position tolerance, single or double plate with posts). `save_drawings` writes PDF/SVG sheets
  and one multi-page PDF; also `PlanetaryDesign.drawing` and `PlanetaryDesign.save_drawings`.
- `emachines.inductance.endwinding` — `EndTurn` (straight extension, axial tier offset per slot
  position, arc factor, empirical end-winding factor λ_w), `coil_end_length`, `mean_turn_length`,
  `phase_resistance` (DC, per phase, from copper area or fill factor, at temperature) and
  `end_winding_inductance` (empirical, 2 μ0 N_s² l_end λ_w / p). Worked example: resistance spread
  of the EP 2 237 392 B1 winding for three end-turn stackings.
- `emachines.inductance.stator` — `StatorInductances` (magnetising, harmonic, slot, tooth-tip and
  end-winding matrices, resistance; total, leakage, positive and zero sequence, imbalance, summary),
  `stator_inductances` and `compare_windings` (side-by-side table with an even-fill check).
- `emachines.gears` — single-stage planetary gear train design, from requirements to a
  manufacturing package (ring fixed, sun in, carrier out; spur gears; mm, N, MPa).
  `involute`: `GearGeometry` (external/internal, profile shift, tip reduction, root form
  diameter), span and over-ball measurements, operating pressure angle, centre distance,
  contact ratio, interference and tip-clearance checks. `layout`: tooth-count search with
  coaxial, assembly and neighbour conditions (also ±1-tooth rings via profile shift),
  `PlanetarySet` with automatic shifts and ring tip reduction, module window from envelope
  diameter and sun shaft/key. `rating`: ISO 6336 pitting and tooth-root safety for both meshes
  (Y_F/Y_S by the 30° tangent, rim factor, K_v, K_Hβ, K_γ, life factors, planet Y_M).
  `components`: DIN 6885 key, planet needle bearing (C_req, ISO 281 estimate, L10h), pin
  bending/deflection, double-plate carrier with posts or single-plate carrier with cantilevered pins,
  ring fixing, axial stack; sun–shaft joints: key, DIN 5480 spline (sliding or tight), press/shrink
  fit (Lamé, fit selection), retaining adhesive, or sun cut on the shaft.
  `manufacturing`: ISO 286 fit limits, ISO 1328-1:2013 tolerances, backlash → tooth thickness
  allowances, ISO 1340 / DIN 3966-1 gear data tables, DXF tooth outlines. `design`:
  `design_planetary(PlanetaryRequirements)` search (carrier type, minimum module) and `write_package` (report, data tables,
  parts list, component dimensions, layout SVG, DXF).
- `emachines.inductance.slot` — slot and tooth-tip leakage by conductor position.
  `slot_permeance(stator, layout, n, part)` gives the specific permeance matrix between slot
  positions, Λ_rs = ∫ A_r A_s / b dy over the conductor body (any taper), plus the opening and
  tooth-tip transition and the tooth-tip leakage; `slot_leakage_inductance(pattern, stator, part)`
  gives the m × m phase matrix, to add to `airgap_inductance`. Validated against the exact
  three-layer matrix (self 1 : 4 : 7) and Pyrhönen's short-pitch factors k1, k2. Worked example:
  the one-phase-per-layer winding of EP 2 237 392 B1, its imbalance and the effect of slot taper.
  Labelled slot-field and taper figures.
- `emachines.winding.pattern` — `WindingPattern`: any stator winding as signed turns per
  phase, slot and named slot position (`slot_turns[phase, slot, position]`), with the coils
  that made it. Builders: `from_star_of_slots`, `distributed` (integer-slot lap, full or short
  pitch), `concentrated` (tooth coils on all teeth, side-by-side or over-under, or on alternate
  teeth), `from_slot_table` and `custom` (a list of `Coil`). Balance check, winding factors,
  series turns, parallel paths and a developed slot plot. `slot_positions` names the positions
  of each layout (`single`, `over_under` with 2 or n layers, `side_by_side`).
- `emachines.inductance.geometry` — `SlotGeometry` (open or semi-closed slot, conductor body
  tapered by `t` from parallel slot to parallel tooth, optional layer separator) and
  `StatorGeometry` (bore, air gap, stack, yoke, end-winding overhang; slot pitch, tooth width,
  outer radius). `regions()` maps each named position to its part of the slot: equal-copper-area
  radial layers, or side-by-side halves. Labelled stator and slot figures in the notebook.
- `nbs/inductance/00_theory.ipynb` — inductance theory page: flux linkage, self and mutual
  inductance, the flux paths that make up a winding's inductance (magnetising, harmonic, slot,
  tooth-tip and end-winding leakage), synchronous, zero-sequence and dq inductances, what each
  standstill measurement reads, and a map from each part to the function that computes it.
  The air-gap notebook's theory is now a labelled step-by-step derivation (winding function,
  flux per tooth, flux linkage, harmonic split, Carter). Figures from
  `nbs/inductance/images/make_theory_figs.py`.
- `emachines.inductance.airgap` — `winding_function` (turns around each tooth, zero mean) and
  its exact Fourier coefficients; `airgap_inductance(pattern, stator, part)` gives the m × m
  air-gap inductance matrix, its magnetising part (ν = p) or the air-gap harmonic leakage,
  with a Carter-corrected gap or a given `g_eff`; `phase_imbalance(L)` reports self and mutual
  spread and positive-to-other-sequence coupling. Validated against the closed-form L_m for
  distributed, fractional-slot and tooth-coil windings and the tabulated σ_δ for q = 1 … 5.

## [0.6.0] — 2026-05-09
### Added
- `emachines.winding.mmf`: MMF harmonic spectrum (pure function, no UI dependency)
- `emachines.magnetics.pm_materials`: permanent magnet material database
- `emachines.motors.dc_motor`: DC motor analytical model

## [0.3.0] — 2026-05-09
### Added
- `emachines.winding.sos` — complete star-of-slots (slot-voltage-phasor) module:
  - `build_star_of_slots(Q, P)` — EMF phasor angles for all slots
  - `build_coil_matrix(Q, P, m, layers, w)` — slot-conductor occupancy matrix;
    includes adjacent go/return fix for degenerate single-layer FSCW (q = 1/2)
  - `assign_phases(Q, P, m, layers, w)` — per-phase signed slot lists (1-indexed)
  - `winding_factor_sos(nu, Q, P, m, layers, w)` — phasor-sum kw for any harmonic ν,
    any winding type (integer-slot, fractional-slot, FSCW)
  - `get_basic_params(Q, P, m)` — q, t, lcm, coil_pitch_full, winding_type classification
  - `check_symmetry(Q, P, m)` — balanced phase check
  - `get_valid_coil_spans(Q, P)` — list of valid spans 1 … Q//(P//2)
  - `is_valid_combination(Q, P, m)` — quick validity check
- `emachines.winding.__init__` — all sos symbols now exported at package level
- 42 new tests in `tests/test_sos.py`

### Changed
- `winding.factors.winding_factor()` — now dispatches to `winding_factor_sos` for
  FSCW (q < 1), using the double-layer convention that matches emetor.com reference values.
  Previously raised `ValueError` for FSCW.
- `winding.factors.distribution_factor()` — `ValueError` for FSCW retained but
  error message updated to point to `winding_factor()` for automatic dispatch.

### Validated
- 12s/10p: kw1 = 0.933 ✓ (emetor)
- 12s/8p:  kw1 = 0.866 ✓ (emetor)
- 9s/8p:   kw1 = 0.945 ✓ (emetor)
- 12s/14p: kw1 = 0.933 ✓ (emetor)
- 24s/4p, 5/6 chording: kw1 = 0.933 ✓ (emetor)
- 92 passing tests, 0 xfailed

## [0.2.0] — 2026-05-08
### Added
- `emachines.magnetics.electrical_steel`:
  - `SteelGrade` dataclass — name, manufacturer, bh_data, loss_data; `.frequencies`,
    `.bh_points`, `.loss_at(freq, B)` methods
  - `SteelDatabase` — loads Voestalpine Excel + ThyssenKrupp/SURA pickle caches
    from a runtime data directory; `.load(grade)` with LRU cache; `.grades`,
    `.manufacturers` properties
  - `SAMPLE_BH`, `SAMPLE_LOSS` — built-in M-19 / M-36 reference data (no files needed)
- `emachines.magnetics.iron_loss` fitting functions:
  - `fit_bertotti(f_arr, B_arr, loss_arr)` — recovers k_h, k_e, k_a; returns r2, rmse
  - `fit_steinmetz(f_arr, B_arr, loss_arr)`
  - `fit_modified_steinmetz(f_arr, B_arr, loss_arr)`
  - `fit_loss_model(f_arr, B_arr, loss_arr, model)` — dispatcher ("Bertotti" | "Steinmetz" | "Modified Steinmetz")
- `pandas>=1.5` added as explicit runtime dependency

### Changed
- `emdesigner/pages/electrical_steel.py` refactored to consume `emachines` —
  ~450 lines of inline math and material loading removed from the web app

## [0.1.0] — 2026-05-07
### Added
- `emachines.winding.factors`:
  - `pitch_factor(nu, coil_span, pole_pitch)` — kp for harmonic ν
  - `distribution_factor(nu, Q, p, m)` — kd for integer-slot windings (q ≥ 1)
  - `winding_factor(nu, Q, p, coil_span, m)` — combined kw
- `emachines.magnetics.bh_models`: Fröhlich analytical BH model and curve fitting
- `emachines.magnetics.iron_loss`:
  - `steinmetz(f, B_peak, k, alpha, beta)`
  - `modified_steinmetz(f, B_peak, k, alpha, beta)` — iGSE form
  - `bertotti(f, B_peak, k_h, k_e, k_a, alpha, beta)` — three-term separation
- `emachines.motors.pmsm`:
  - `PMSMParams` dataclass (p, Ld, Lq, psi_m, Rs, J)
  - `back_emf(omega_e, psi_m)`
  - `torque(params, id, iq)` — excitation + reluctance torque
  - `dq_currents(params, omega_e, Vd, Vq)` — steady-state solver
- `pyproject.toml` — hatchling build, PyPI metadata, Python ≥ 3.9
- MIT License

### Fixed
- Corrected GitHub username in project URLs (`vnaveendeepak` → `NaveenDeepak`)
- Lowered minimum Python from 3.10 to 3.9 to match emdesigner Docker environment
