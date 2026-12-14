"""One small icon per national park, drawn on a 24x24 grid as simple layered shapes (original drawings of each
park's best-known landmark; no logos). Layers: [path, fill] or [path, "none", stroke, width].
Used by the planner map (SVG in the artifact, canvas images in MapLibre on the site)."""
C = "#f3e6c0"      # cream foreground
D = "#1d2a20"      # dark detail
W = "#ffffff"
SNOW = "#ffffff"
WATER = "#4f93c9"
ROCK = "#e7a26b"
GREEN = "#9cc995"

M = {
 # --- Sierra and California
 "halfdome": [["M2 20 L4 16 Q6 9 10.5 6.5 Q13 5.3 15 6 L15.5 20Z", "#d9d2c3"], ["M15 6 L15.5 20 L17 20 L16.4 7Z", "#9d978b"], ["M2 20 L6 17 L8 20Z M16 20 L19 15 L22 20Z", "#4f8c54"]],
 "sequoia": [["M10 21 L10.6 10 H13.4 L14 21Z", "#d0794c"], ["M12 2 Q17 5 17 9 Q17 12 12 12 Q7 12 7 9 Q7 5 12 2Z", GREEN], ["M3 21 H21", "none", C, 1.2]],
 "redwood": [["M11 21 L11.4 6 H12.6 L13 21Z", "#d0794c"], ["M12 1.5 L15 7 L13.6 7 L16 11 L13.8 11 L16.5 15 L7.5 15 L10.2 11 L8 11 L10.4 7 L9 7Z", GREEN], ["M5 21 L6.5 13 L8 21Z M17 21 L18.5 12 L20 21Z", "#6fa36a"]],
 "kingscanyon": [["M2 6 L7 7 Q9 16 12 17 Q15 16 17 7 L22 6 V20 H2Z", C], ["M10 20 Q12 17 14 20Z", WATER], ["M2 6 L5 3 L7 7Z M17 7 L19 3 L22 6Z", SNOW]],
 "joshua": [["M11.2 21 V12", "none", C, 2], ["M11.2 13 Q8 11 7.5 7", "none", C, 1.6], ["M11.2 12 Q14 10 15 6.5", "none", C, 1.6], ["M11.2 15 Q15 14 17 11", "none", C, 1.4], ["M7.5 7 m-2 0 a2 2.4 0 1 0 4 0 a2 2.4 0 1 0 -4 0 M15 6.5 m-2 0 a2 2.4 0 1 0 4 0 a2 2.4 0 1 0 -4 0 M17 11 m-1.8 0 a1.8 2.2 0 1 0 3.6 0 a1.8 2.2 0 1 0 -3.6 0", GREEN]],
 "deathvalley": [["M19 6 m-3 0 a3 3 0 1 0 6 0 a3 3 0 1 0 -6 0", "#ffc46b"], ["M2 19 Q7 11 12 16 Q16 10 22 15 V21 H2Z", ROCK], ["M2 19 Q7 11 12 16", "none", C, 1]],
 "pinnacles": [["M3 20 Q3 11 6 9 Q9 11 8 20Z M8 20 Q8 7 12 4 Q16 7 15 20Z M15 20 Q15 12 18 10 Q21 13 21 20Z", ROCK], ["M12 4 Q14 6 14.5 10", "none", "#b06a3d", 0.8]],
 "channel": [["M2 17 V10 Q4 8 8 9 L10 12 Q12 7 15 7 Q20 8 22 12 V17Z", ROCK], ["M10 17 Q10 12 12.5 12 Q15 12 15 17Z", "#1d4a66"], ["M2 18.5 Q5 17 8 18.5 T14 18.5 T22 18.5", "none", WATER, 1.2]],
 "lassen": [["M3 20 L10 7 H14 L21 20Z", "#c9a07a"], ["M10 7 H14 L15.5 10 L13 9 L12 11 L10.5 9 L8.5 10Z", SNOW], ["M9 4 Q10 2 12 3 Q14 1 15 3", "none", C, 0.9]],
 "redwoodnp": None,  # filled below (same as redwood)
 # --- Pacific Northwest and Alaska
 "craterlake": [["M2 14 Q12 3 22 14 Q12 21 2 14Z", "#b9a57f"], ["M5 14 Q12 8 19 14 Q12 18 5 14Z", "#2f6fb0"], ["M13 14 L14.6 11.5 L16.2 14Z", "#3a5a3a"]],
 "rainier": [["M2 20 L9 8 Q12 5 15 8 L22 20Z", "#7c9bb3"], ["M8 10 L9 8 Q12 5 15 8 L16.5 10.5 L14 9.5 L12.5 12 L11 9.6 L9.5 11Z", SNOW], ["M2 20 L5 15 L8 20Z M17 20 L20 14 L22 20Z", "#3d6b44"]],
 "olympic": [["M14 21 Q13 15 14 9 Q15 5 18 6 L20 9 L20 21Z", "#8a7a66"], ["M3 21 L5 8 L7 21Z M6 21 L8.5 5 L11 21Z", "#4f8c54"], ["M2 21.5 Q6 20 10 21.5 T22 21.5", "none", WATER, 1.2]],
 "northcascades": [["M2 20 L6 10 L8 13 L11 4 L13 9 L15 6 L18 12 L22 20Z", "#9ab0c4"], ["M11 4 L13 9 L12 8 L10.6 9.5 L9.8 7.5Z M15 6 L16.5 9 L15 8.5 L14 9.6Z", SNOW], ["M2 20 Q12 17 22 20 V21 H2Z", "#3a7aa6"]],
 "denali": [["M1 20 L8 9 L10 11 L13 4 L16 9 L18 8 L23 20Z", "#9db3c8"], ["M13 4 L16 9 L14.6 8.2 L13.4 10 L12 8 L10.4 9.6 L11 8.5Z", SNOW]],
 "kenai": [["M12 15 Q10 9 4 8 Q8 12 11 16 V20 H13 V16 Q16 12 20 8 Q14 9 12 15Z", C], ["M2 20.5 Q6 19 10 20.5 T22 20.5", "none", WATER, 1.4]],
 "glacierbay": [["M2 16 V8 L5 7 L7 9 L10 6 L13 8 L16 6 L19 8 L22 7 V16Z", "#dff0fb"], ["M6 9 V16 M10 7 V16 M14 8 V16 M18 8 V16", "none", "#7fb5dc", 0.9], ["M2 16 H22 V21 H2Z", "#2f6fb0"]],
 "katmai": [["M3 17 Q3 12 8 11.5 Q10 9 13 10 Q17 9.5 19 12 L21.5 12.5 Q22 14 20 14.5 L19.5 18 H17.5 V16 H10 V18 H8 V16 Q5 16 5 18 H3Z", "#c58b5a"], ["M19.6 11.6 L20.4 10.6 L21 11.8", C], ["M2 20 Q6 18.5 10 20 T22 20", "none", WATER, 1.3]],
 "wrangell": [["M1 20 L5 12 L8 14 L11 6 L14 11 L17 7 L23 20Z", "#9fb0be"], ["M11 6 L14 11 L12.5 10 L11 11.5 L9.6 9.5Z M17 7 L19 10.5 L17.6 10 L16.2 11Z", SNOW]],
 "gates": [["M1 20 L6 8 L9 13 L12 5 L15 12 L18 9 L23 20Z", "#7d8fa6"], ["M2 20 Q12 16 22 20", "none", WATER, 1.2], ["M12 5 L14 9.5 L12.6 8.8 L11.2 10Z", SNOW]],
 "kobuk": [["M2 18 Q7 11 12 15 Q16 9 22 14 V20 H2Z", "#e6c68e"], ["M3 9 H8 M3 7 H6", "none", C, 0.8], ["M15 4 Q17 3 19 4.5", "none", C, 0.8]],
 "lakeclark": [["M4 13 L10 5 H12 L18 13Z", "#9a8a7a"], ["M10 5 H12 L13 7 L11 6.4 L9.4 7Z", SNOW], ["M2 13 H22 V20 H2Z", "#2f6fb0"], ["M6 14.5 L10 19 H12 L16 14.5Z", "#4f86b8"]],
 # --- Rockies
 "yellowstone": [["M10 19 Q8.5 12 10.6 9 Q9.6 5 12 2.5 Q14.4 5 13.4 9 Q15.5 12 14 19Z", W], ["M3 21 Q12 15 21 21Z", "#e0b04f"], ["M7 20 Q12 17.5 17 20", "none", "#4fa3c9", 1]],
 "tetons": [["M1 20 L6 12 L8 14 L11 5 L13 10 L15 3 L17 11 L19 9 L23 20Z", "#8e9fb3"], ["M15 3 L17 11 L15.6 9.5 L14.6 11 L13.6 8Z M11 5 L12.6 9 L11.4 8.4Z", SNOW], ["M1 20 H23 V21.5 H1Z", "#3a7aa6"]],
 "glacier": [["M1 20 L7 6 L10 10 L13 5 L17 11 L23 20Z", "#8a98a8"], ["M7 6 L9 9 L8 9.6 L6.6 8.6Z M13 5 L15.4 8.6 L13.8 8 L12.4 9.4Z", SNOW], ["M3 20 Q12 15 21 20Z", "#3d9bc1"]],
 "rocky": [["M1 20 L7 9 L9 11 L12 4 L14 8 L16 7 L23 20Z", "#9aa7b4"], ["M12 4 L14 8 L12.8 7.6 L11.6 9 L10.6 7Z", SNOW], ["M3 21 L4.5 15 L6 21Z M18 21 L19.5 14 L21 21Z", "#3d6b44"]],
 "sanddunes": [["M1 12 L6 5 L9 9 L12 4 L16 10 L23 12Z", "#7d8a9c"], ["M12 4 L14 7 L12.6 6.6Z", SNOW], ["M1 20 Q6 11 12 15 Q17 10 23 14 V21 H1Z", "#e3b77a"]],
 "blackcanyon": [["M2 4 H9 L11 20 H2Z M22 4 H15 L13 20 H22Z", "#5c5552"], ["M3.5 8 L8 10 M17 9 L21 7 M4 14 L9.4 13", "none", "#d9a3c9", 0.9], ["M11 20 H13", "none", WATER, 1.4]],
 "mesaverde": [["M2 3 H22 V7 Q12 5 4 9.5 V21 H2Z", "#c9935f"], ["M6 14 H9.5 V19 H6Z M10.5 11.5 H14 V19 H10.5Z M15 15 H19 V19 H15Z", C], ["M11.6 13 H12.8 V14.4 H11.6Z M7.2 15.8 H8.2 V17 H7.2Z", D]],
 "wildbison": [["M3 16 Q2.5 10 7 9 Q9 6.5 12 8 H17 Q20.5 8.5 21 12 V18 H19 V14.8 H17 V18 H15 V14.6 H9.5 V18 H7.5 V14.6 Q5.5 14.6 5.5 16.5 V18.5 H3.5Z", "#7a5233"], ["M3 12.2 Q2 11 3.4 10.4 M7 9 Q6 7.5 7.4 7", "none", C, 0.8], ["M2 20 H22", "none", GREEN, 1.2]],
 # --- Southwest and Utah
 "grandcanyon": [["M2 7 H9 L9.6 10 L10.4 10 L11 14 L11.6 20 H2Z", "#c8663b"], ["M22 7 H15 L14.4 10 L13.6 10 L13 14 L12.4 20 H22Z", "#c8663b"], ["M2 10 H9.6 M2 14 H11 M22 10 H14.4 M22 14 H13", "none", "#f0b07a", 1.1], ["M11.6 20 H12.4", "none", WATER, 1.6]],
 "zion": [["M3 21 V10 L5.5 5 L8.5 6 V3 L12.5 2 L14.5 8 L17.5 7 L21 12 V21Z", "#d77a4a"], ["M3 13 H21 M3 16.5 H21", "none", "#f2c9a0", 1], ["M11 21 Q12 18 13 21Z", "#4f8c54"]],
 "bryce": [["M3 21 V12 Q4 10 5 12 V21Z M7 21 V7.5 Q8.2 5.5 9.4 7.5 V21Z M11.5 21 V10 Q12.6 8 13.7 10 V21Z M15.8 21 V6.5 Q17 4.5 18.2 6.5 V21Z M19.6 21 V13 Q20.4 11.6 21.2 13 V21Z", "#e08a50"], ["M7 11 H9.4 M15.8 10 H18.2 M11.5 13.5 H13.7", "none", "#f6d3a8", 1]],
 "arches": [["M3 20 V12 Q3 5 12 5 Q21 5 21 12 V20 H16 V13 Q16 9 12 9 Q8 9 8 13 V20Z", "#d9733f"], ["M2 20 H22 V21.5 H2Z", "#b55a2e"]],
 "canyonlands": [["M2 9 H10 L11 12 H2Z M14 7 H21 L22 10 H14Z M2 12 H11.5 L12 20 H2Z M13.5 10 H22 V20 H13Z", "#c76b3d"], ["M12 20 Q12.5 15 13.3 12", "none", WATER, 1.2]],
 "capitolreef": [["M2 21 V11 H22 V21Z", "#b85f3a"], ["M2 14 H22 M2 17.5 H22", "none", "#e9b98d", 1], ["M7 11 Q12 3 17 11Z", "#f5ecd8"]],
 "petrified": [["M3 12 H17 V17 H3Z", "#b98a6a"], ["M17 14.5 m-2.5 0 a2.5 2.5 0 1 0 5 0 a2.5 2.5 0 1 0 -5 0", "#e08ab0"], ["M17 14.5 m-1.2 0 a1.2 1.2 0 1 0 2.4 0 a1.2 1.2 0 1 0 -2.4 0", "#f6c36b"], ["M5 13.5 H15 M5 15.5 H15", "none", "#e6c6a8", 0.8], ["M2 19 H22", "none", ROCK, 1.2]],
 "saguaro": [["M11 20.5 V5 Q12 3.4 13 5 V20.5Z", "#7fbf7a"], ["M7.6 13.4 V9 Q8.3 7.8 9 9 V12 H11 V13.6 H8.6 Q7.6 13.6 7.6 13.4Z", "#7fbf7a"], ["M16.4 11.4 V7 Q15.7 5.8 15 7 V10 H13 V11.6 H15.4 Q16.4 11.6 16.4 11.4Z", "#7fbf7a"], ["M2 20.5 H22", "none", ROCK, 1.3]],
 "chiricahua": [["M4 21 V13 Q5 11 6 13 V21Z M9 21 V9 Q10 7.5 11 9 V21Z M14 21 V11 Q15 9.5 16 11 V21Z M18.5 21 V14 Q19.3 12.8 20.1 14 V21Z", "#b9a080"], ["M5 11.6 m-1.6 0 a1.6 1.2 0 1 0 3.2 0 a1.6 1.2 0 1 0 -3.2 0 M10 7.6 m-1.8 0 a1.8 1.4 0 1 0 3.6 0 a1.8 1.4 0 1 0 -3.6 0 M15 9.8 m-1.5 0 a1.5 1.1 0 1 0 3 0 a1.5 1.1 0 1 0 -3 0", "#d8c4a4"]],
 "whitesands": [["M1 19 Q7 10 12 15 Q16 9 23 13 V21 H1Z", "#ffffff"], ["M1 19 Q7 10 12 15", "none", "#bcd3e6", 1], ["M18 6 m-2.4 0 a2.4 2.4 0 1 0 4.8 0 a2.4 2.4 0 1 0 -4.8 0", "#ffd36b"]],
 "carlsbad": [["M2 21 V9 Q12 1 22 9 V21Z", "#b9a58b"], ["M6 21 Q6 11 12 11 Q18 11 18 21Z", "#2a1f1a"], ["M8 13 L8.6 15.6 L9.2 13Z M11.4 11.2 L12 14 L12.6 11.2Z M15 13 L15.6 15.4 L16.2 13Z", "#b9a58b"], ["M10 6 Q11 5 12 6 Q13 5 14 6 L12 7Z", D]],
 "guadalupe": [["M2 21 V15 L6 13 L9 5 Q11 4 12 4.2 V21Z", "#d8c3a0"], ["M12 4.2 L13 21 H22 V18 L17 16 L14 14Z", "#a8936f"], ["M2 21 H22", "none", GREEN, 1]],
 "bigbend": [["M2 5 H9 L10 21 H2Z M22 5 H15 L14 21 H22Z", "#a8653e"], ["M10 21 Q12 17 14 21Z", WATER], ["M19.5 3 m-1.6 0 a1.6 1.6 0 1 0 3.2 0 a1.6 1.6 0 1 0 -3.2 0", "#ffc46b"]],
 "greatbasin": [["M11.4 21 Q10.5 16 12.5 13 Q14 10 12 7", "none", "#c8a67e", 2], ["M12.5 13 Q16 12 18 9 M12 9 Q9 8 7 6", "none", "#c8a67e", 1.2], ["M18 9 m-2 0 a2 1.4 0 1 0 4 0 a2 1.4 0 1 0 -4 0 M7 6 m-2 0 a2 1.4 0 1 0 4 0 a2 1.4 0 1 0 -4 0 M12 6.5 m-1.8 0 a1.8 1.3 0 1 0 3.6 0 a1.8 1.3 0 1 0 -3.6 0", "#6d9b63"], ["M2 21 H22", "none", "#9aa7b4", 1.2]],
 "haleakala": [["M2 15 Q6 8 12 8 Q18 8 22 15Z", "#9a5a48"], ["M6 15 Q12 10 18 15Z", "#5a3330"], ["M9 13.5 L10 12 L11 13.5Z M13.6 14 L14.4 12.8 L15.2 14Z", "#c27a5a"], ["M2 18 Q6 16.5 10 18 T18 18 T22 18", "none", W, 1.4], ["M18.5 4 m-2 0 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0", "#ffc46b"]],
 "hawaiivolcanoes": [["M2 20 L8 11 H16 L22 20Z", "#4a3a3a"], ["M8 11 H16 L13 14 L11 13Z", "#ff7a2a"], ["M12 14 Q10 17 13 20", "none", "#ff9a3a", 1.2], ["M10 9 Q8 6 11 4.5 Q12 2 14.5 4 Q17 4 15.5 7", "none", "#cfcfcf", 1.1]],
 # --- Midwest, Plains and East
 "badlands": [["M1 20 L4 12 L7 13 L10 7 L13 8 L16 13 L19 11 L23 20Z", "#d9b08f"], ["M3 16 H21 M5 13.6 H17.4 M8.6 10.4 H14", "none", "#c06a54", 1]],
 "windcave": [["M2 21 V10 Q12 2 22 10 V21Z", "#c4ad8a"], ["M2 10 Q12 2 22 10", "none", "#8aa77a", 1.6], ["M7 21 Q7 12 12 12 Q17 12 17 21Z", "#2a1f1a"], ["M9 14 L11 16 L13 14 L15 16", "none", "#c4ad8a", 0.8]],
 "gatewayarch": [["M4 21 Q12 -9 20 21 L18.4 21 Q12 -4 5.6 21Z", "#dfe6ec"], ["M2 21 H22", "none", WATER, 1.3]],
 "hotsprings": [["M3 21 V12 H21 V21Z", "#c9b48a"], ["M3 12 L12 7 L21 12Z", "#a6553a"], ["M6 14 H8 V19 H6Z M11 14 H13 V19 H11Z M16 14 H18 V19 H16Z", "#5b3e2a"], ["M8 5 Q7 3.5 8.5 2.5 M12 4.5 Q11 3 12.5 2 M16 5 Q15 3.5 16.5 2.5", "none", C, 0.9]],
 "mammothcave": [["M2 21 V8 Q12 0 22 8 V21Z", "#9c8b74"], ["M5 21 Q5 10 12 10 Q19 10 19 21Z", "#251c17"], ["M7.5 13 L8 15.5 L8.5 13Z M10.6 10.8 L11.1 13.8 L11.6 10.8Z M14.2 11.4 L14.7 14 L15.2 11.4Z M16.6 14 L17 16 L17.4 14Z", "#9c8b74"], ["M2 8 Q12 0 22 8", "none", "#6f9b5d", 1.6]],
 "indianadunes": [["M1 14 Q7 6 14 11 Q18 9 23 12 V15 H1Z", "#e6c68e"], ["M5 9 L5.6 6 M7 8 L8 5 M16 10 L16.4 7.6", "none", "#7fb36e", 0.9], ["M1 15 H23 V21 H1Z", "#3a7aa6"], ["M3 17.5 Q6 16.5 9 17.5 T15 17.5 T21 17.5", "none", W, 0.8]],
 "isleroyale": [["M2 16 Q12 9 22 16Z", "#5e8a4f"], ["M6 14 L7.5 9 L9 14Z M10 13 L12 7 L14 13Z M15 14 L16.5 9.5 L18 14Z", "#2f5a3a"], ["M2 16 H22 V21 H2Z", "#2f6fb0"]],
 "voyageurs": [["M2 13 H22 V21 H2Z", "#2f6fb0"], ["M5 15.5 Q12 19.5 19 15.5 Q12 17 5 15.5Z", "#c9935f"], ["M4 13 L6 7 L8 13Z M8 13 L10.5 5 L13 13Z M16 13 L18 8 L20 13Z", "#2f5a3a"], ["M14 17 L16 13", "none", C, 0.8]],
 "cuyahoga": [["M2 5 H10 V21 H2Z M14 5 H22 V21 H14Z", "#6f5a46"], ["M10 5 H14 V18 H10Z", "#cfe7f5"], ["M11 7 V17 M13 7 V17", "none", W, 0.7], ["M8 18 Q12 16 16 18 V21 H8Z", "#4f93c9"], ["M2 5 H10 M14 5 H22", "none", "#5d9a5a", 1.6]],
 "smokies": [["M1 17 Q5 9 9 13 Q13 7 17 12 Q20 9 23 13 V21 H1Z", "#3d6b44"], ["M1 13 Q6 6 11 10 Q15 5 23 9 V13 Q19 10 17 12 Q13 7 9 13 Q5 9 1 17Z", "#7fa9c2"], ["M2 8 Q8 6 14 7 T22 6", "none", "#d8e6ef", 1]],
 "shenandoah": [["M1 18 Q6 12 11 15 Q16 10 23 14 V21 H1Z", "#3d6b44"], ["M1 14 Q7 7 13 11 Q18 7 23 10 V14 Q16 10 11 15 Q6 12 1 18Z", "#6f95b3"], ["M2 20 Q8 17 14 19 T22 18", "none", "#e0b04f", 1.1]],
 "newriver": [["M2 21 V9 L7 12 L9 21Z M22 21 V9 L17 12 L15 21Z", "#6f8b5a"], ["M3 9 Q12 0 21 9", "none", "#c9935f", 1.5], ["M3 9 H21", "none", "#c9935f", 1.1], ["M6 9 L7.5 6.5 M9 9 L9.8 5 M12 9 V4.6 M15 9 L14.2 5 M18 9 L16.5 6.5", "none", "#c9935f", 0.7], ["M9 21 Q12 18 15 21Z", WATER]],
 "congaree": [["M9.5 18 Q10.5 12 11 6 H13 Q13.5 12 14.5 18Z", "#8a6a4a"], ["M12 1.5 Q17.5 3 17 7 Q16 9.5 12 9 Q8 9.5 7 7 Q6.5 3 12 1.5Z", "#6fa36a"], ["M5 19 L5.6 16.5 L6.2 19Z M17.5 19 L18.1 16.6 L18.7 19Z", "#8a6a4a"], ["M2 19.5 Q7 18 12 19.5 T22 19.5", "none", "#6aa0a0", 1.3]],
 "acadia": [["M10.4 19 L11.1 8 H12.9 L13.6 19Z", W], ["M10.6 5.8 H13.4 V8 H10.6Z", "#ffd36b"], ["M10.2 5.8 L12 3.6 L13.8 5.8Z", "#c0392b"], ["M2 21 Q6 15 10 18 L14 18 Q18 15 22 21Z", "#8a7a6a"], ["M14.4 6.4 L19 5 M14.4 7.4 L19 8", "none", "#ffd36b", 0.7]],
 "everglades": [["M2 17 H22 V21 H2Z", "#4f8c7a"], ["M4 17 L5 9 L6 17Z M7 17 L8.6 6 L10 17Z M11 17 L12 10 L13 17Z M15 17 L16.6 7 L18 17Z M19 17 L19.8 11 L20.6 17Z", "#b9c77a"], ["M3 19 Q6 18 9 19 T15 19 T21 19", "none", "#cfe8e0", 0.8]],
 "biscayne": [["M2 15 H22 V21 H2Z", "#2fa0c0"], ["M5 15 Q12 12 19 15Z", "#f0dca8"], ["M11.6 14 Q11 9 13 5", "none", "#8a6a4a", 1.2], ["M13 5 Q9 4 7 6 M13 5 Q16 3 19 5 M13 5 Q14 8 16.5 8.5 M13 5 Q11 7 9 9", "none", "#5fb05f", 1.1], ["M6 18 L8 17.5 L7.4 18.6Z M15 19 L17 18.5 L16.4 19.6Z", "#ffb36b"]],
 "drytortugas": [["M2 16 H22 V21 H2Z", "#2fa0c0"], ["M4 16 L7 11 H17 L20 16Z", "#c0704a"], ["M7.5 13 H8.5 M11.5 13 H12.5 M15.5 13 H16.5", "none", "#5a2f20", 0.9], ["M15 11 V7 H16 V11Z", W], ["M14.6 6.2 H16.4 V7 H14.6Z", "#ffd36b"]],
 "virginislands": [["M2 15 H22 V21 H2Z", "#2fb4c8"], ["M3 15 Q8 9 14 12 Q18 10 21 15Z", "#4f9a55"], ["M3 15 Q12 16.5 21 15", "none", "#f6e3b0", 1.2], ["M8 18 L10 17.4 L9.4 18.6Z", "#ffb36b"]],
 "samoa": [["M2 15 H22 V21 H2Z", "#2fa0c0"], ["M4 15 L8 7 L12 10 L15 6 L20 15Z", "#3f8a4a"], ["M15 6 Q14 3 16 2", "none", W, 0.8], ["M2 17.5 Q6 16.5 10 17.5 T18 17.5 T22 17.5", "none", W, 0.8]],
}
M["redwoodnp"] = M["redwood"]

DESERT, MOUNT, FOREST, WATERBG, VOLC, ARCTIC, CAVE, PLAINS = "#8a4a2a", "#2e4a5c", "#2b4f33", "#1f4f6b", "#4a2a2a", "#34506a", "#3a3046", "#5a4a2a"
# park short name -> (motif, background)
PARK = {
 "Acadia": ("acadia", WATERBG), "Arches": ("arches", DESERT), "Badlands": ("badlands", PLAINS), "Big Bend": ("bigbend", DESERT),
 "Biscayne": ("biscayne", WATERBG), "Black Canyon": ("blackcanyon", MOUNT), "Bryce Canyon": ("bryce", DESERT), "Canyonlands": ("canyonlands", DESERT),
 "Capitol Reef": ("capitolreef", DESERT), "Carlsbad Caverns": ("carlsbad", CAVE), "Channel Islands": ("channel", WATERBG), "Chiricahua": ("chiricahua", DESERT),
 "Congaree": ("congaree", FOREST), "Crater Lake": ("craterlake", MOUNT), "Cuyahoga Valley": ("cuyahoga", FOREST), "Death Valley": ("deathvalley", DESERT),
 "Denali": ("denali", ARCTIC), "Dry Tortugas": ("drytortugas", WATERBG), "Everglades": ("everglades", WATERBG), "Gates of the Arctic": ("gates", ARCTIC),
 "Gateway Arch": ("gatewayarch", "#2a3f5a"), "Glacier Bay": ("glacierbay", ARCTIC), "Glacier": ("glacier", MOUNT), "Grand Canyon": ("grandcanyon", DESERT),
 "Grand Teton": ("tetons", MOUNT), "Great Basin": ("greatbasin", MOUNT), "Great Sand Dunes": ("sanddunes", DESERT), "Great Smoky Mountains": ("smokies", FOREST),
 "Guadalupe Mountains": ("guadalupe", DESERT), "Haleakalā": ("haleakala", VOLC), "Hawaiʻi Volcanoes": ("hawaiivolcanoes", VOLC), "Hot Springs": ("hotsprings", FOREST),
 "Indiana Dunes": ("indianadunes", WATERBG), "Isle Royale": ("isleroyale", WATERBG), "Joshua Tree": ("joshua", DESERT), "Katmai": ("katmai", ARCTIC),
 "Kenai Fjords": ("kenai", WATERBG), "Kings Canyon": ("kingscanyon", MOUNT), "Kobuk Valley": ("kobuk", ARCTIC), "Lake Clark": ("lakeclark", ARCTIC),
 "Lassen Volcanic": ("lassen", VOLC), "Mammoth Cave": ("mammothcave", CAVE), "Mesa Verde": ("mesaverde", DESERT), "Mount Rainier": ("rainier", MOUNT),
 "American Samoa": ("samoa", WATERBG), "New River Gorge": ("newriver", FOREST), "North Cascades": ("northcascades", MOUNT), "Olympic": ("olympic", FOREST),
 "Petrified Forest": ("petrified", DESERT), "Pinnacles": ("pinnacles", DESERT), "Redwood": ("redwoodnp", FOREST), "Rocky Mountain": ("rocky", MOUNT),
 "Saguaro": ("saguaro", DESERT), "Sequoia": ("sequoia", FOREST), "Shenandoah": ("shenandoah", FOREST), "Theodore Roosevelt": ("wildbison", PLAINS),
 "Virgin Islands": ("virginislands", WATERBG), "Voyageurs": ("voyageurs", WATERBG), "White Sands": ("whitesands", "#3f6f8f"), "Wind Cave": ("windcave", PLAINS),
 "Wrangell–St. Elias": ("wrangell", ARCTIC), "Yellowstone": ("yellowstone", "#2f4f3f"), "Yosemite": ("halfdome", MOUNT), "Zion": ("zion", DESERT),
}
WHAT = {"halfdome": "Half Dome", "yellowstone": "Old Faithful", "arches": "Delicate Arch", "gatewayarch": "the Gateway Arch", "craterlake": "Wizard Island",
        "tetons": "the Teton peaks", "bryce": "the hoodoos", "grandcanyon": "the canyon walls", "acadia": "Bass Harbor Head Light", "drytortugas": "Fort Jefferson",
        "sequoia": "the giant sequoias", "redwoodnp": "the coast redwoods", "saguaro": "a saguaro", "joshua": "a Joshua tree", "kenai": "a whale tail",
        "katmai": "a brown bear", "wildbison": "a bison", "mesaverde": "Cliff Palace", "capitolreef": "Capitol Dome", "newriver": "the New River Gorge Bridge",
        "denali": "Denali", "rainier": "Mount Rainier", "lassen": "Lassen Peak", "cuyahoga": "Brandywine Falls", "hotsprings": "Bathhouse Row",
        "guadalupe": "El Capitan", "greatbasin": "a bristlecone pine", "petrified": "petrified logs", "carlsbad": "the cave and its bats"}

def svg_inner(name, x, y, size):
    """SVG markup for a park icon centered at x,y with the given width (used for previews)."""
    mot, bg = PARK[name]; s = size / 24
    out = f'<g transform="translate({x - size / 2},{y - size / 2}) scale({s})"><rect x="0.6" y="0.6" width="22.8" height="22.8" rx="5" fill="{bg}" stroke="{C}" stroke-width="1.2"/>'
    for L in M[mot]:
        out += f'<path d="{L[0]}" fill="{L[1]}"' + (f' stroke="{L[2]}" stroke-width="{L[3]}" stroke-linecap="round"' if len(L) > 2 else "") + "/>"
    return out + "</g>"
