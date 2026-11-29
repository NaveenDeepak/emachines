# Single-stage helical gear pair: design report

External helical pair, pinion driving. 20° normal pressure angle, ISO 53 profile A. Lengths in mm, torques in N·m, stresses in MPa. Calculated with `emachines.gears.helical`.

## Requirements

| Item | Value |
|---|---|
| ratio | 3.0 |
| torque_in | 20.0 |
| n_in | 3000.0 |
| shaft_d1 | 15.0 |
| shaft_d2 | None |
| torque_peak | 40.0 |
| life_h | 20000 |
| priority | balanced |
| centre_distance | None |
| hub_joint1 | auto |
| hub_joint2 | key |
| ratio_tol | 0.02 |
| K_A | 1.25 |
| K_Hbeta | 1.15 |
| materials | {'pinion': 'case_carburized', 'gear': 'case_carburized'} |
| grade | 6 |
| flank_finish | ground |
| S_Hmin | 1.0 |
| S_Fmin | 1.4 |
| alternating | False |
| m_min | 0.5 |
| m_max | 4.0 |
| series_ii | False |
| z1_range | (14, 30) |
| b_d_max | 1.0 |
| face_max | None |
| eps_beta_min | 1.0 |
| prefer_hunting | False |
| span1 | None |
| span2 | None |
| output shaft (sized) | Ø25 |

## Helix angle

Priority 'balanced' — balanced: ε_β ≥ 1 at a modest face width, axial thrust that deep groove ball bearings take. β = 12.00° gives ε_β = 1.01 (ε_γ = 2.51) at b = 23 mm, and an axial force F_a = 21 % of F_t (326 N at the rated torque).

The tooth counts 17/51 share the factor 17 (not hunting), because the exact ratio 3 was preferred. That is acceptable for hardened and ground gears. For hobbed or through-hardened gears, a hunting pair within the ratio tolerance (`prefer_hunting=True`) spreads wear better.

## Gear pair

```
u = 3.0000 (17/51), m_n = 1.5 mm, β = 12.000° (right/left), α_n = 20°, a_w = 52.5000 mm
  gear       z       x     k*         d        da        df      b
  pinion    17  +0.305  0.006    26.070    29.966    23.233   23.0
  gear      51  -0.058  0.006    78.209    81.017    74.284   23.0
  ε_α 1.492, ε_β 1.015, ε_γ 2.507, α_wt 21.443°, β_w 12.081°
  checks: all pass
```

Speeds: pinion 3000 rpm, gear -1000.0 rpm (opposite direction). Mesh frequency 850 Hz. Pitch line velocity 4.12 m/s.

Tooth forces at the rated torque 20 N·m: F_t = 1524 N, F_r = 598 N, F_a = 326 N (on the operating pitch circle Ø26.250). At the peak 40 N·m: F_t = 3048 N, F_a = 652 N.

CAD: extrude the DXF outline by the face width with a twist of +21.49° (pinion) and -7.16° (gear); positive is a right-hand helix.

## Load capacity (ISO 6336)

### Fatigue at 20 N·m, 3000 rpm, 20000 h

Factors: K_A = 1.250, K_v = 1.094, K_Hbeta = 1.150, K_Fbeta = 1.127, K_Halpha = 1.551, Z_H = 2.384, Z_E = 189.812, Z_eps = 0.819, Z_beta = 1.011, Z_B = 1.000, Z_D = 1.000, Y_eps = 0.734, Y_beta = 0.900, Y_M = 1.000, Z_LvR = 0.920

```
gear        cycles      σH     σHP    S_H      σF     σFP    S_F  Y_Fa  Y_Sa   Y_B  Z_NT  Y_NT
pinion    3.60e+09    1081    1210   1.12     285     620   3.05  2.40  1.69  1.00  0.88  0.87
gear      1.20e+09    1081    1252   1.16     278     633   3.19  2.34  1.69  1.00  0.91  0.89
min S_H = 1.12 (need 1.0), min S_F = 3.05 (need 1.4); limited by pitting of the pinion
```

### Static check at the peak 40 N·m (K_A = 1, 10³ cycles)

```
gear        cycles      σH     σHP    S_H      σF     σFP    S_F  Y_Fa  Y_Sa   Y_B  Z_NT  Y_NT
pinion    1.00e+03    1139    2208   1.94     316    1786   7.90  2.40  1.69  1.00  1.60  2.50
gear      3.33e+02    1139    2208   1.94     309    1786   8.09  2.34  1.69  1.00  1.60  2.50
min S_H = 1.94 (need 1.0), min S_F = 7.90 (need 1.4); limited by pitting of the gear
```

## Backlash and tooth thickness

Required minimum normal backlash 0.087 mm; centre distance tolerance ±15 µm.

| Gear | A_sne | A_sni |
|---|---|---|
| pinion | -0.055 | -0.085 |
| gear | -0.055 | -0.090 |

Normal backlash 0.093 to 0.175 mm; circumferential on the pitch circle 0.101 to 0.192 mm (8.9′ to 16.8′ at the output).

## Gear data — pinion

| Item | Symbol | Value |
|---|---|---|
| Gear |  | pinion |
| Type |  | helical, external |
| Number of teeth | z | 17 |
| Normal module | m_n | 1.5 mm |
| Normal pressure angle | α_n | 20° |
| Helix angle | β | 12.0000° (12° 0.00′) |
| Hand of helix |  | right |
| Transverse module | m_t | 1.53351 mm |
| Transverse pressure angle | α_t | 20.4103° |
| Base helix angle | β_b | 11.2665° |
| Lead | p_z | 385.311 mm |
| Basic rack profile |  | ISO 53 profile A: h_aP = 1 m_n, h_fP = 1.25 m_n, ρ_fP = 0.38 m_n |
| Profile shift coefficient | x_n | +0.3046 |
| Reference diameter | d | 26.0697 mm |
| Base diameter | d_b | 24.4330 mm |
| Tip diameter | d_a | 29.966 mm h11 (0/-0.130) |
| Root diameter | d_f | 23.233 mm (max) |
| Root form diameter | d_Ff | ≤ 24.630 mm (active profile starts at 24.738 mm) |
| Face width | b | 23 mm ±0.1 |
| Normal tooth thickness on d (arc) | s_n | 2.6888 mm, allowances -0.055/-0.085 mm |
| Span measurement (normal plane) | W_k (k = 3) | 11.7117 / 11.6835 mm |
| Dimension over balls | M_d (D_M = 2.61 mm) | 30.1777 / 30.1166 mm (odd z: balls in one transverse plane, across one tooth space) |
| Flank tolerance class |  | ISO 1328-1:2013 class 6 |
| Single pitch tolerance | f_pT | 8 µm |
| Total cumulative pitch tolerance | F_pT | 23 µm |
| Total profile tolerance | F_αT | 8 µm |
| Profile slope tolerance | f_HαT | ±5 µm |
| Total helix tolerance | F_βT | 9 µm |
| Helix slope tolerance | f_HβT | ±8.5 µm (crown 3–5 µm recommended) |
| Radial runout tolerance | F_rT | 20 µm |
| Mating gear |  | gear, z = 51, left hand |
| Centre distance | a_w | 52.5000 mm ±15 µm |
| Material |  | 20MnCr5 (1.7147) or 18CrNiMo7-6 (1.6587) |
| Heat treatment |  | case carburized, hardened and tempered |
| Hardness |  | 58–62 HRC surface, core 30–42 HRC |
| Hardening depth |  | CHD 550 HV1 = 0.30–0.45 mm after grinding (ISO 2639) |
| Flank roughness |  | Ra ≤ 0.4 µm (Rz ≤ 3) |
| Root roughness |  | Ra ≤ 3.2 µm, no grinding notch in the root |
| Tip edge |  | chamfer or round 0.1–0.15 m_n (0.15–0.22 mm); break the acute end-face edge of the helix |
| Process route |  | turn shaft between centres (journals as datum) → hob (helical, hob swivelled to β) → carburize, harden, temper → grind journals and shoulders → grind flanks (generating or profile grinding) |

## Gear data — gear

| Item | Symbol | Value |
|---|---|---|
| Gear |  | gear |
| Type |  | helical, external |
| Number of teeth | z | 51 |
| Normal module | m_n | 1.5 mm |
| Normal pressure angle | α_n | 20° |
| Helix angle | β | 12.0000° (12° 0.00′) |
| Hand of helix |  | left |
| Transverse module | m_t | 1.53351 mm |
| Transverse pressure angle | α_t | 20.4103° |
| Base helix angle | β_b | 11.2665° |
| Lead | p_z | 1155.932 mm |
| Basic rack profile |  | ISO 53 profile A: h_aP = 1 m_n, h_fP = 1.25 m_n, ρ_fP = 0.38 m_n |
| Profile shift coefficient | x_n | -0.0583 |
| Reference diameter | d | 78.2091 mm |
| Base diameter | d_b | 73.2990 mm |
| Tip diameter | d_a | 81.017 mm h11 (0/-0.220) |
| Root diameter | d_f | 74.284 mm (max) |
| Root form diameter | d_Ff | ≤ 75.518 mm (active profile starts at 76.258 mm) |
| Face width | b | 23 mm ±0.1 |
| Normal tooth thickness on d (arc) | s_n | 2.2925 mm, allowances -0.055/-0.090 mm |
| Span measurement (normal plane) | W_k (k = 6) | 25.3847 / 25.3519 mm |
| Dimension over balls | M_d (D_M = 2.62 mm) | 81.6216 / 81.5317 mm (odd z: balls in one transverse plane, across one tooth space) |
| Flank tolerance class |  | ISO 1328-1:2013 class 6 |
| Single pitch tolerance | f_pT | 8 µm |
| Total cumulative pitch tolerance | F_pT | 26 µm |
| Total profile tolerance | F_αT | 9.5 µm |
| Profile slope tolerance | f_HαT | ±6 µm |
| Total helix tolerance | F_βT | 9.5 µm |
| Helix slope tolerance | f_HβT | ±8.5 µm |
| Radial runout tolerance | F_rT | 23 µm |
| Mating gear |  | pinion, z = 17, right hand |
| Centre distance | a_w | 52.5000 mm ±15 µm |
| Material |  | 20MnCr5 (1.7147) or 18CrNiMo7-6 (1.6587) |
| Heat treatment |  | case carburized, hardened and tempered |
| Hardness |  | 58–62 HRC surface, core 30–42 HRC |
| Hardening depth |  | CHD 550 HV1 = 0.30–0.45 mm after grinding (ISO 2639) |
| Flank roughness |  | Ra ≤ 0.4 µm (Rz ≤ 3) |
| Root roughness |  | Ra ≤ 3.2 µm, no grinding notch in the root |
| Tip edge |  | chamfer or round 0.1–0.15 m_n (0.15–0.22 mm); break the acute end-face edge of the helix |
| Process route |  | turn blank (bore and faces as datum) → hob (helical, hob swivelled to β) → carburize, harden, temper → grind bore and faces → grind flanks (generating or profile grinding) |

## Components

| Part | Feature | Specification |
|---|---|---|
| pinion shaft | teeth | cut on the shaft; bearing shoulders stand above the root: 11.1 mm hob run-out each side of the teeth |
| input shaft | bearing journal A | Ø25 k5 (+0.011/+0.002) for 6205 (located (takes F_a)), shoulder per bearing maker; journal stepped up from Ø15 |
| input shaft | bearing journal B | Ø20 k5 (+0.011/+0.002) for 6204 (floating), shoulder per bearing maker; journal stepped up from Ø15 |
| pinion | faces | run-out to bore/journals ≤ 0.013 mm |
| gear | bore | Ø25 H7 (+0.021/0) (shaft k6), hub length 30 mm |
| gear | key groove | width 8 P9 (-0.015/-0.051), depth 28.3 +0.1 over bore side |
| output shaft | key seat | width 8 P9, depth t1 = 4 +0.1 mm; DIN 6885-1 A 8 × 7 × 28 |
| output shaft | axial location | shaft shoulder + DIN 471 retaining ring or nut for F_a = 326 N (both directions) |
| output shaft | bearing journal A | Ø25 k5 (+0.011/+0.002) for 6005 (located (takes F_a)), shoulder per bearing maker |
| output shaft | bearing journal B | Ø25 k5 (+0.011/+0.002) for 6005 (floating), shoulder per bearing maker |
| gear | faces | run-out to bore/journals ≤ 0.019 mm |
| housing | centre distance | 52.500 ±15 µm |
| housing | axis parallelism | f_Σβ ≤ 14 µm, f_Σδ ≤ 27 µm over the 66 mm bearing span (ISO/TR 10064-3) |
| housing | bearing bores | bearing seats H7 (or K6 for the located bearing under reversing load), coaxial within IT5 |

### Pinion joint

- joint: integral
- shaft_d: 15
- bore_fit: none: teeth cut on the shaft
- shaft_torsion: 10.15
- hob_runout: 11.14
- note: bearing shoulders stand above the root: 11.1 mm hob run-out each side of the teeth
- axial: carried by the shaft into the located bearing

### Gear joint

- joint: key
- shaft_d: 25
- rim: 21.34
- bore_fit: H7 (shaft k6)
- key: DIN 6885-1 A 8 × 7 × 28
- key_b: 8
- t1: 4
- t2: 3.3
- key_length: 28
- key_pressure: 98
- hub_length: 30
- axial: shaft shoulder + DIN 471 retaining ring or nut for F_a = 326 N (both directions)

### Pinion shaft

- span: 66.27
- gear_from_A: 33.14
- hob_runout: 11.14
- M_max: 27.98
- T: 20
- d_min: 17.37
- d: 15
- section_at_gear: 23.23
- deflection_at_gear: 0.01902
- deflection_per_mn: 0.01268

### Gear shaft

- span: 41
- gear_from_A: 20.5
- hob_runout: 0
- M_max: 20.04
- T: 58.8
- d_min: 20.57
- d: 25
- section_at_gear: 25
- deflection_at_gear: 0.0005838
- deflection_per_mn: 0.0003892

### Bearings

| Bearing | Role | F_R [N] | F_a [N] | P [N] | n [rpm] | C_req [kN] | Selected | L10h ≈ [h] |
|---|---|---|---|---|---|---|---|---|
| pinion_A | located (takes F_a) | 844 | 326 | 962 | 3000 | 14.74 | 6205 (25 × 52 × 15, C_r ≈ 14.8 kN) | 2.02e+04 |
| pinion_B | floating | 844 | 0 | 844 | 3000 | 12.94 | 6204 (20 × 47 × 14, C_r ≈ 13.5 kN) | 2.27e+04 |
| gear_A | located (takes F_a) | 978 | 326 | 1037 | 1000 | 11.02 | 6005 (25 × 47 × 12, C_r ≈ 11.9 kN) | 2.52e+04 |
| gear_B | floating | 978 | 0 | 978 | 1000 | 10.39 | 6005 (25 × 47 × 12, C_r ≈ 11.9 kN) | 3.01e+04 |

## Checks

- ✓ pinion shaft torsion at the root diameter: 10.2 MPa (need ≤ 60)
- ✓ gear rim under the roots / tooth depth: 6.34  (need ≥ 1.2)
- ✓ gear key flank pressure: 98 MPa (need ≤ 150)
- ✓ pinion shaft section at the gear vs strength minimum (root diameter): 23.2 mm (need ≥ 17.4)
- ✓ bearing pinion_A found with C_r ≥ C_req: 1  (need ≥ 1)
- ✓ bearing pinion_B found with C_r ≥ C_req: 1  (need ≥ 1)
- ✓ gear shaft section at the gear vs strength minimum: 25 mm (need ≥ 20.6)
- ✓ bearing gear_A found with C_r ≥ C_req: 1  (need ≥ 1)
- ✓ bearing gear_B found with C_r ≥ C_req: 1  (need ≥ 1)
- ✓ bearing outer rings A clear in the housing wall ((D1 + D2)/2 + 3 mm): 52.5 mm (need ≤ 52.5)
- ✓ bearing outer rings B clear in the housing wall ((D1 + D2)/2 + 3 mm): 50 mm (need ≤ 52.5)
- ✓ fatigue rating: S_H 1.12 ≥ 1.0, S_F 3.05 ≥ 1.4
- ✓ peak (static): S_H 1.94 ≥ 1.0, S_F 7.90 ≥ 1.4
- ✓ overlap ratio ε_β 1.01 ≥ 1.0
- note: pinion shaft deflection at the mesh 19.0 µm (0.013 m_n; keep below about 0.01 m_n or raise K_Hβ)
- note: gear shaft deflection at the mesh 0.6 µm (0.000 m_n; keep below about 0.01 m_n or raise K_Hβ)

## Lubrication

v = 4.1 m/s: ISO VG 220 EP gear oil, splash lubrication, or NLGI 00 grease for sealed-for-life units

## Parts list

| # | Part | Qty | Description | Material / standard |
|---|---|---|---|---|
| 1 | Pinion shaft | 1 | z 17, m_n 1.5, β 12.00° right, b 23, journals Ø15 k5 | 20MnCr5 (1.7147) or 18CrNiMo7-6 (1.6587), case carburized, hardened and tempered |
| 2 | Gear | 1 | z 51, m_n 1.5, β 12.00° left, b 23, bore Ø25 | 20MnCr5 (1.7147) or 18CrNiMo7-6 (1.6587), case carburized, hardened and tempered |
| 3 | Parallel key (gear) | 1 | DIN 6885-1 A 8 × 7 × 28 | C45+C, DIN 6885-1 |
| 4 | Retaining ring (gear) | 1 | DIN 471 for Ø25 shaft (axial location against F_a) | spring steel |
| 5 | Output shaft | 1 | Ø25, journals k5 | 42CrMo4 Q&T (1.7225) or C45 |
| 6 | Deep groove ball bearing | 1 | 6205 (25 × 52 × 15, C_r ≈ 14.8 kN) | ISO 15, 2RS or Z shields as the lubrication needs |
| 7 | Deep groove ball bearing | 1 | 6204 (20 × 47 × 14, C_r ≈ 13.5 kN) | ISO 15, 2RS or Z shields as the lubrication needs |
| 8 | Deep groove ball bearing | 2 | 6005 (25 × 47 × 12, C_r ≈ 11.9 kN) | ISO 15, 2RS or Z shields as the lubrication needs |
| 9 | Bearing retaining ring / cover | 2 | locate bearing A of each shaft in both directions |  |
| 10 | Shaft seal | 2 | radial lip seals Ø15 and Ø25 (DIN 3760) where shafts leave the housing | NBR or FKM |

## Assumptions to confirm before release

- Material allowables are ISO 6336-5 MQ typical values; confirm with the steel certificate and heat treater.
- K_Hβ = 1.15 assumes the gear between two bearings in a stiff housing, with a crowned or helix-corrected pinion.
- K_Hα uses the ISO 6336-1 table; below K_A·F_t/b = 100 N/mm it takes the light-load value ε_αn.
- Bearing ratings are typical catalogue values for deep groove ball bearings; confirm C_r, C_0 and the speed limit with the bearing maker, and consider an angular contact or four-point bearing at A if F_a/F_R is high.
- Bearing loads take the unfavourable sign of the axial moment on both bearings (reversing drive).
- Tooth thickness tolerances follow DIN 3967 practice; agree them with the gear shop.
- The DXF fillet is a circle approximating the hob's elliptical transverse fillet.
- Re-check the final design in a full ISO 6336 tool if any safety factor is within 10 % of its minimum.
