from gs_lib import Q
AR = ("general-studies", "04-aptitude-arithmetic")
RE = ("general-studies", "05-reasoning")
G = "APGCLGS-2023"
A = "AEGCLGS-2023"

def P(where, code, n, topic, stem, opts, ans, steps, also, nature="NUMERICAL"):
    sol = f"**Steps:** {steps}" + (f"\n\n**Also remember:** {also}" if also else "")
    return Q(where, f"{code.lower().replace('gs-2023','-gs-2023')}-{n}", topic, [(code, n, 1)], stem, opts, ans, sol, nature=nature)

# ---------------- AEGCL 2023 Q1-25 ----------------
P(AR, A, 1, "gs-apt-speed", "A monkey climbs a slippery pole 12 metres high. It rises 1 metre in every 1 minute and slips half a metre in every next minute. Find the time (in minutes) taken to reach the top of the pole.",
  ["45", "48", "44", "38"], "A",
  "Net 0.5 m per 2 min. The last 1 m climb starts from 11 m: 11 ÷ 0.5 = 22 cycles = 44 min; +1 min climb = **45 min**.",
  "the final climb has no slip — 48 forgets this.")
P(AR, A, 2, "gs-apt-speed", "In A hours and B minutes, a man travels C miles. The man's speed in miles per hour is",
  ["C/(60 + B)", "C/(A + B)", "60C/(60A + B)", "60/(60 + B)"], "C",
  "Time $= A + \\frac{B}{60} = \\frac{60A + B}{60}$ h. Speed $= C\\div$ time $= \\dfrac{60C}{60A + B}$.",
  "convert minutes to hours before dividing.")
P(AR, A, 3, "gs-apt-speed", "Two trains start at the same point and travel in opposite directions. If one train travels at 30 miles per hour and the other at 50 miles per hour, then the time lapsed before they are 240 miles apart is",
  ["1 hour", "1.5 hours", "0.5 hour", "3 hours"], "D",
  "Opposite directions → speeds add: 80 mph. 240 ÷ 80 = **3 h**.", "same direction → subtract.")
P(AR, A, 4, "gs-apt-speed", "A car covers a distance in 50 minutes at an average speed of 48 kmph. The speed at which the car should run to reduce the time of journey to 40 minutes will be",
  ["50 kmph", "55 kmph", "60 kmph", "70 kmph"], "C",
  "Distance $= 48\\times\\frac{50}{60} = 40$ km. 40 km in 40 min = **60 kmph**.", "speed × time = constant → 48 × 50 = v × 40.")
P(AR, A, 5, "gs-apt-speed", "A cyclist travels 30 miles at a speed of 15 miles per hour. If he returns along the same path and the entire trip takes 5/2 hours, then the speed at which he has to return will be",
  ["15 mph", "25 mph", "40 mph", "60 mph"], "D",
  "Going: 30 ÷ 15 = 2 h. Return time = 2.5 − 2 = 0.5 h → 30 ÷ 0.5 = **60 mph**.", "")
P(RE, A, 6, "gs-re-series", "Complete the series: 17, 44, 62, 53, ?",
  ["66", "26", "29", "63"], "B",
  "Digit sums: 1+7 = 4+4 = 6+2 = 5+3 = 8. Option with digit sum 8: **26**.", "try differences first; when they look random, try digit sums.")
P(RE, A, 8, "gs-re-series", "Complete the series: 5, 3, 8, 11, ?, 30",
  ["13", "17", "19", "38"], "C",
  "Each term = sum of the previous two: 3 + 8 = 11, 8 + 11 = **19**, 11 + 19 = 30 ✓.", "Fibonacci-type series.")
P(RE, A, 9, "gs-re-series", "Complete the series: ?, 19, 37, 61, 91, 127, 169",
  ["17", "13", "11", "7"], "D",
  "Differences 18, 24, 30, 36, 42 (+6). Before 18 comes 12: 19 − 12 = **7**.", "second differences constant → quadratic pattern.")
P(RE, A, 10, "gs-re-series", "Complete the series: 12, 32, 72, 152, ?, 632",
  ["815", "613", "515", "312"], "D",
  "×2 + 8: 152 × 2 + 8 = **312**; 312 × 2 + 8 = 632 ✓.", "check the next term too.")
P(RE, A, 11, "gs-re-series", "Bacteria : Microscope :: Moon : ?",
  ["Night", "Earth", "Satellite", "Telescope"], "D",
  "We see bacteria with a microscope; the moon with a **telescope**.", "make a sentence for the first pair.", nature="THEORY")
P(RE, A, 12, "gs-re-series", "LNPR : TVXZ :: NPRT : ?",
  ["FHJL", "FLJH", "VXZB", "JLHF"], "C",
  "Each letter +8: L→T, N→V, P→X, R→Z. N→V, P→X, R→Z, T→B (wraps) → **VXZB**.", "after Z, start again at A.")
P(RE, A, 13, "gs-re-series", "27 : 125 :: 64 : ?",
  ["517", "162", "216", "273"], "C",
  "3³ : 5³ :: 4³ : 6³ = **216**.", "know cubes up to 12³ = 1728.")
P(RE, A, 14, "gs-re-series", "EGIK : FILO :: FHJL : ?",
  ["JGMP", "JGPM", "GJMP", "GMJP"], "C",
  "Shifts +1, +2, +3, +4: F→G, H→J, J→M, L→P → **GJMP**.", "")
P(RE, A, 16, "gs-re-series", "PLUMBER : REBMULP :: ? : LABREV",
  ["JVERAL", "VERBLE", "VERBAL", "VABREL"], "C",
  "The second word is the first written backwards; LABREV backwards = **VERBAL**.", "", nature="THEORY")
P(RE, A, 17, "gs-re-directions", "S walks towards South for 20 m and from there she goes towards right-hand side for 10 m and again turns right-hand side for 15 m. She is in which direction now from the starting point?",
  ["South-West", "North-East", "East", "South-East"], "A",
  "South 20; right (west) 10; right (north) 15 → 5 m south and 10 m west of start → **South-West**.", "facing south, right = west.")
P(RE, A, 19, "gs-re-directions", "If North is replaced by South-East, then which of the following directions will replace North-West?",
  ["North-West", "South-West", "East", "South"], "C",
  "N → SE is 135° clockwise. NW + 135° clockwise = **East**.", "rotate every direction by the same angle.")
P(RE, A, 20, "gs-re-directions", "A man is facing West. He turns 45 degree in the clockwise direction and then another 180 degree in the same direction and then 270 degree in the anticlockwise direction. Find which direction he is facing now.",
  ["South-West", "West", "South", "East-South"], "A",
  "Net = 45 + 180 − 270 = −45° (anticlockwise). West turned 45° anticlockwise = **South-West**.", "add clockwise, subtract anticlockwise.")
P(RE, A, 21, "gs-re-directions", "A child went 90 metres East, turned right and went 20 metres, turned right again and went 30 metres, then went 100 metres North and met his father. How far did the son meet his father from the starting point?",
  ["80 metres", "90 metres", "100 metres", "110 metres"], "C",
  "East 90 − west 30 = 60 m east; south 20, north 100 → 80 m north. Distance $= \\sqrt{60^2 + 80^2} = $ **100 m**.", "6-8-10 triangle.")
P(RE, A, 22, "gs-re-directions", "Pointing to a photograph, a man said, \"I have no brother or sister but that man's father is my father's son.\" Whose photograph was it?",
  ["His own", "His son", "His father", "His grandfather"], "B",
  "No siblings → 'my father's son' = me. So that man's father is me → **my son**.", "replace phrases from the end.", nature="THEORY")
P(RE, A, 23, "gs-re-series", "If 'air' is called 'green', 'green' is called 'red', 'red' is called 'sea', 'sea' is called 'blue', 'blue' is called 'water' and 'water' is called 'pink', then what is the colour of grass?",
  ["Green", "Air", "Red", "Pink"], "C",
  "Grass is green, and green is called **red**.", "answer in the new names.", nature="THEORY")
P(RE, A, 24, "gs-re-series", "Arrange in a meaningful sequence: 1. Infection 2. Consultation 3. Doctor 4. Treatment 5. Recovery",
  ["1, 3, 4, 5, 2", "1, 3, 2, 4, 5", "1, 2, 3, 4, 5", "2, 3, 5, 1, 4"], "B",
  "Infection → Doctor → Consultation → Treatment → Recovery: **1, 3, 2, 4, 5**.", "", nature="THEORY")
P(RE, A, 25, "gs-re-series", "If in a certain language, NOIDA is coded as OPJEB, how is DELHI coded in that language?",
  ["CDKGH", "EFMIJ", "FGNJK", "IHLED"], "B",
  "Each letter +1: D→E, E→F, L→M, H→I, I→J → **EFMIJ**.", "")

# ---------------- APGCL 2023 Q26-48 ----------------
P(AR, G, 26, "gs-apt-speed", "A man has to reach Mumbai, which is 500 km away, in 10 hours. His starting speed for 3 hours was 60 km/hr. For the next 200 km, his speed was 50 km/hr. By what speed must he travel now so as to reach Mumbai in the decided time of 10 hours?",
  ["40 km/hr", "50 km/hr", "60 km/hr", "20 km/hr"], "A",
  "180 km in 3 h; 200 km in 4 h → 380 km in 7 h. Left: 120 km in 3 h → **40 km/h**.", "")
P(AR, G, 27, "gs-apt-speed", "P, Q and R are in a cycle race of 4500 m. P cycles twice as fast as Q. R cycles 1/3rd as fast as Q. R completes the race in 45 minutes. Then where was Q from the finishing point when P finished the race?",
  ["300 m", "1500 m", "2250 m", "3000 m"], "C",
  "R: 100 m/min; Q: 300; P: 600. P finishes in 7.5 min; Q has done 2250 m → **2250 m** from the finish.", "")
P(AR, G, 28, "gs-apt-speed", "A car travelling with 5/7th of its actual speed covers 42 km in 1 hour 40 minutes 48 seconds. Find the actual speed of the car.",
  ["17.5 km/hr", "35 km/hr", "25 km/hr", "30 km/hr"], "B",
  "Time = 1 + 40/60 + 48/3600 = 1.68 h. Speed = 42/1.68 = 25 km/h = 5/7 of actual → actual = **35 km/h**.", "")
P(AR, G, 29, "gs-apt-speed", "A walks from Jammu to Delhi and at the same time B starts walking from Delhi to Jammu. After passing each other, they complete their journeys in 361 hours and 289 hours, respectively. Find out the ratio of the speed of A to that of B.",
  ["17 : 19", "289 : 361", "361 : 289", "19 : 17"], "A",
  "$v_A : v_B = \\sqrt{t_B} : \\sqrt{t_A} = 17 : 19$.", "the one who takes longer after meeting is slower.")
P(AR, G, 30, "gs-apt-speed", "Rohan drives from his home at a speed of 30 km/hr and reaches his bank 20 minutes late. The next day he increases his speed by 15 km/hr but still he is late by 8 minutes. How far is his bank from his home?",
  ["18 km", "35 km", "20 km", "27 km"], "A",
  "$\\frac d{30} - \\frac d{45} = \\frac{12}{60}$ → $\\frac d{90} = 0.2$ → **18 km**.", "")
P(RE, G, 31, "gs-re-series", "Complete the series: 17, 13, 11, 7, 5, ?",
  ["−1", "1", "0", "2"], "B",
  "Differences −4, −2, −4, −2 → next −4: 5 − 4 = **1**.", "alternating differences.")
P(RE, G, 33, "gs-re-series", "Complete the series: 4, 9, 19, 39, ?",
  ["49", "79", "89", "59"], "B",
  "×2 + 1: 39 × 2 + 1 = **79**.", "")
P(RE, G, 34, "gs-re-series", "Complete the series: 7, 11, 13, 17, 19, ?",
  ["21", "23", "25", "27"], "B",
  "Prime numbers → **23**.", "21 = 3 × 7 is not prime.")
P(RE, G, 35, "gs-re-series", "Complete the series: KUZ, MOX, OIV, QET, ?",
  ["SAR", "SBR", "SZR", "SMR"], "A",
  "1st letters +2 (K M O Q **S**); 2nd −6 (U O I E **A**); 3rd −2 (Z X V T **R**) → **SAR**.", "treat each letter position as its own series.")
for n, stem, opts, ans, why in [
    (36, "Light : Sun :: Heat : ?", ["Smoke", "Moon", "Fire", "Star"], "C", "light comes from the sun; heat from **fire**"),
    (37, "Odometer : Mileage :: Compass : ?", ["Speed", "Hiking", "Needle", "Direction"], "D", "an odometer measures mileage; a compass shows **direction**"),
    (38, "Optimist : Cheerful :: Pessimist : ?", ["Gloomy", "Mean", "Petty", "Helpful"], "A", "an optimist is cheerful; a pessimist is **gloomy**"),
    (39, "Pen : Poet :: Needle : ?", ["Thread", "Button", "Sewing", "Tailor"], "D", "the tool and its user: needle – **tailor**"),
    (40, "Exercise : Gym :: Eating : ?", ["Food", "Dieting", "Fitness", "Restaurant"], "D", "the activity and its place: eating – **restaurant**")]:
    P(RE, G, n, "gs-re-series", f"Complete the analogy: {stem}", opts, ans, why[0].upper() + why[1:] + ".", "say the first pair as a sentence.", nature="THEORY")
P(RE, G, 41, "gs-re-directions", "One morning U and V were talking to each other face-to-face at a crossing. If V's shadow was exactly to the left of U, which direction was U facing?",
  ["East", "West", "North", "South"], "C",
  "Morning sun in the east → shadows point **west**. So U's left = west → U faces **North**.", "evening shadows point east.")
P(RE, G, 42, "gs-re-directions", "A man walks 5 km towards south and then turns to the right. After walking 3 km, he turns to the left and walks 5 km. Now in which direction is he from the starting place?",
  ["West", "South", "North-West", "South-West"], "D",
  "South 5, west 3, south 5 → 10 km south, 3 km west → **South-West**.", "")
P(RE, G, 44, "gs-re-directions", "A boy rode his bicycle northward, then turned left and rode 1 km and again turned left and rode 2 km. He found himself 1 km west of his starting point. How far did he ride northward initially?",
  ["1 km", "2 km", "3 km", "5 km"], "B",
  "North $x$, west 1, south 2 → ends $(x - 2)$ north and 1 west. It is exactly 1 km west → $x - 2 = 0$ → **2 km**.", "")
P(RE, G, 45, "gs-re-directions", "Some boys are sitting in three rows, all facing north. A is in the middle row, P is just to the right of A in the same row, Q is just behind P, and R is in the north of A. In which direction of R is Q?",
  ["South", "South-West", "North-West", "South-East"], "D",
  "Facing north, right = east: P east of A; Q south of P; R north of A → Q is **South-East** of R.", "", nature="THEORY")
P(AR, G, 46, "gs-apt-basics", "A picture is copied onto a sheet of paper 8.5 inches by 10 inches. A 1.5 inch margin is left all around. What area in square inches does the picture cover?",
  ["76", "35", "49", "38.5"], "D",
  "(8.5 − 3) × (10 − 3) = 5.5 × 7 = **38.5**.", "subtract the margin from both sides.")
P(RE, G, 47, "gs-re-directions", "A cube is painted blue on two adjacent surfaces, black on the surfaces opposite to the blue surfaces and green on the remaining surfaces. Now the cube is cut into 216 smaller cubes of equal sizes. Find the number of cubes with no surface painted.",
  ["56", "48", "32", "64"], "D",
  "All six faces painted; $n = 6$ → unpainted $= (n - 2)^3 = 4^3 = $ **64**.", "colours do not matter here.")
P(RE, G, 48, "gs-re-directions", "A dice is numbered from 1 to 6 in different ways. If 1 is adjacent to 2, 4 and 6, then which of the following statements is necessarily true?",
  ["2 is opposite to 6.", "1 is adjacent to 3.", "3 is adjacent to 5.", "3 is opposite to 5."], "C",
  "1 touches four faces: 2, 4, 6 and one of 3/5; the other is opposite 1. The face opposite 1 touches all four of 1's neighbours, which include the other of 3/5 → **3 and 5 are adjacent**.", "each face has 4 neighbours and 1 opposite.", nature="THEORY")
