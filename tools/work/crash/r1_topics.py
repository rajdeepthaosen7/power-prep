"""Round 1 notes: add topics to chapters.yml (text insert, keeps comments) and re-tag questions-crash-1.yml."""
import re, sys, os
ROOT = "/home/claude/pp-repo/content"
PLAN = {
 ("power-systems","line-performance","06-line-performance"): [
   ("ps6-line-models","Line models, regulation and efficiency","01-line-models.md",
        ["transmission-line-voltage-regulation-149","transmission-line-losses-efficiency-154"]),
   ("ps6-sil-ferranti","Surge impedance, SIL and Ferranti effect","02-sil-ferranti.md",
        ["transmission-line-sil-surge-impedance-148","transmission-line-ferranti-effect-150","transmission-line-propagation-wavelength-108",
         "transmission-line-distortionless-line-260","transmission-line-transmission-configuration-228"]),
   ("ps6-travelling-waves","Travelling waves","03-travelling-waves.md",["travelling-waves-cable-parameters-112"])],
 ("electrical-machines",None,"02-dc-machines"): [
   ("em2-construction-emf","Construction, windings, emf and armature reaction","01-construction-emf.md",
        ["dc-machines-armature-winding-96","dc-machines-emf-equation-99","dc-machines-armature-reaction-61","dc-machines-generator-basics-62"]),
   ("em2-motor","DC motor: back emf, torque, speed and types","02-motor.md",
        ["dc-machines-motor-torque-speed-98","dc-machines-motor-back-emf-current-139","dc-machines-motor-applications-63"]),
   ("em2-starting-control-braking","Starting, speed control and braking","03-starting-control-braking.md",
        ["dc-machines-motor-starting-97","dc-machines-speed-direction-control-102","dc-machines-braking-66"])],
 ("signals-systems",None,"05-laplace-transform"): [
   ("sg5-laplace","Laplace transform, properties and value theorems","01-laplace.md",["laplace-transform-incl-final-value-theorem-58"]),
   ("sg5-lti-response","LTI system response with Laplace","02-lti-response.md",["lti-system-response-laplace-52"])],
 ("control-systems",None,"02-time-response"): [
   ("ct2-first-order","Order, type and first-order response","01-first-order.md",
        ["first-order-system-time-constant-80","dominant-pole-approximation-357","transfer-function-basics-type-order-81"]),
   ("ct2-second-order","Second-order response","02-second-order.md",["second-order-system-damping-overshoot-79"]),
   ("ct2-steady-state-error","Steady-state error","03-steady-state-error.md",["steady-state-error-196","steady-state-error-error-constants-312"])],
 ("measurements",None,"03-power-energy"): [
   ("me3-wattmeter","The wattmeter","01-wattmeter.md",["wattmeter-connections-errors-86","wattmeter-calibration-phantom-loading-2"]),
   ("me3-three-phase","Three-phase power: two-wattmeter method","02-three-phase.md",["power-measurement-blondel-two-wattmeter-120"]),
   ("me3-energy-meter","Energy meter","03-energy-meter.md",["energy-meter-constant-rev-kwh-3"])],
 ("analog-digital",None,"07-op-amps"): [
   ("ad7-basics","Ideal op-amp and feedback","01-ideal-feedback.md",
        ["op-amp-basics-ideal-gbw-instrumentation-amp-10","op-amp-feedback-topologies-219","op-amp-circuits-saturation-limiting-335"]),
   ("ad7-circuits","Op-amp circuits","02-circuits.md",["op-amp-circuits-221"]),
   ("ad7-filters-oscillators","Active filters and oscillators","03-filters-oscillators.md",["op-amp-active-filters-9","oscillators-wien-bridge-250"])],
 ("power-electronics",None,"03-controlled-rectifiers"): [
   ("pe3-converters","Controlled rectifiers: output, overlap, inverter mode","01-converters.md",
        ["controlled-rectifiers-output-v-pf-overlap-18","dual-converter-four-quadrant-20"]),
   ("pe3-input-pf","Input current, harmonics and power factor","02-input-pf-harmonics.md",
        ["harmonics-input-power-factor-234","input-power-factor-with-harmonics-distortion-factor-339"])],
 ("electric-circuits",None,"04-theorems"): [
   ("ec4-superposition","Superposition","01-superposition.md",["superposition-164"]),
   ("ec4-thevenin-norton","Thevenin and Norton","02-thevenin-norton.md",["thevenin-norton-36","dependent-sources-impedance-237"]),
   ("ec4-max-power","Maximum power transfer","03-max-power.md",["maximum-power-transfer-40"])],
 ("electromagnetic-fields",None,"03-magnetostatics"): [
   ("ef3-biot-ampere","Biot-Savart and Ampere's law","01-biot-ampere.md",
        ["biot-savart-ampere-s-law-49","curl-ampere-s-law-current-density-170"]),
   ("ef3-b-field-boundaries","Div B, boundaries and Lorentz force","02-b-field-boundaries-force.md",
        ["divergence-of-b-solenoidal-field-133","magnetic-boundary-conditions-288","lorentz-force-charge-in-e-and-b-fields-351"])],
}
for (subj,_,d), topics in PLAN.items():
    cy = os.path.join(ROOT, subj, "chapters.yml")
    s = open(cy).read()
    m = re.search(r"\n    dir: " + re.escape(d) + r"\n", s)
    assert m, (subj, d)
    if "\n    topics:" not in s[m.end(): s.find("\n  - slug:", m.end()) if s.find("\n  - slug:", m.end()) > 0 else len(s)]:
        block = "    topics:\n" + "".join(f'      - {{slug: {t}, name: "{n}", note: {f}}}\n' for t, n, f, _ in topics)
        s = s[:m.end()] + block + s[m.end():]
        open(cy, "w").write(s)
    qf = os.path.join(ROOT, subj, d, "questions-crash-1.yml")
    q = open(qf).read()
    for t, _, f, olds in topics:
        assert os.path.exists(os.path.join(ROOT, subj, d, "notes", f)), f
        for o in olds:
            q = q.replace(f"  topic: {o}\n", f"  topic: {t}\n")
    left = re.findall(r"^  topic: (?!(ps6|em2|sg5|ct2|me3|ad7|pe3|ec4|ef3)-)(.*)$", q, re.M)
    assert not left, (qf, left)
    open(qf, "w").write(q)
    print("ok", subj, d)
