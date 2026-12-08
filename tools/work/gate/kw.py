import json, re, sys
d = json.load(open(sys.argv[1]))
kw = r"ideal|current source|voltage source|dependent|controlled|\blinear\b|non-?linear|bilateral|passive|active element|time.?varying|time.?invariant|power (absorbed|delivered|supplied|dissipated|consumed)|absorb|energy|stored|inductor|capacitor|lamp|bulb|filament|heater|charge|nullator|realiz|element|watt|resistivity|cable"
skip = r"transformer|synchronous|induction (motor|machine)|thyristor|diode|transistor|op.?amp|amplifier|rectifier|chopper|inverter|generator|transmission line|wattmeter|voltmeter|ammeter|bridge|\bbus\b|relay|circuit breaker|load flow|fault|microprocessor|z-transform|fourier|semiconductor|MOSFET|BJT|converter|DC motor|alternator|power system|state.space|transfer function|root locus|nyquist|bode|eigen|matrix|probability|integral|differential equation"
for p, qs in d.items():
    for k, q in qs.items():
        t = re.sub(r"\s+", " ", q["text"])
        if len(t) < 30: continue
        if re.search(kw, t, re.I) and not re.search(skip, t[:300], re.I):
            print(f"{p} {k} p{q['page']}: {t[:170]}")
