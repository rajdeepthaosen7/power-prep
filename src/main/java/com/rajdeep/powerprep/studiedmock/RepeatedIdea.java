package com.rajdeep.powerprep.studiedmock;

import java.util.List;
import java.util.Set;

/**
 * An idea that GATE EE asks nearly every year, with the topics that hold it. A growing mock asks each one at least once when a
 * chapter of it is new (owner, 1 Jan 2027: "the topics you found repeated. So are each mock taking care of that?"). The list comes
 * from the analysis of ten years of papers, page /gate/analysis; the topics from reading where its questions stand.
 */
record RepeatedIdea(String name, Set<String> topics) {
    static final List<RepeatedIdea> ALL = List.of(
        idea("eigenvalues", "la-eigenvalues"),
        idea("residue and contour integral", "cv-integral-formula", "cv-residues", "cv-cauchy-theorem"),
        idea("gradient and line integral", "vec-gradient", "vec-line-integrals", "vec-green-stokes"),
        idea("one differential equation", "de-basics", "de-first-order-linear", "de-constant-coefficients", "de-particular-integrals", "de-cauchy-euler"),
        idea("probability and average value", "prob-conditional-bayes", "prob-random-variables", "prob-discrete-distributions", "prob-continuous-distributions"),
        idea("RC or RL circuit when a switch opens or closes", "ec5-initial-final", "ec5-first-order"),
        idea("AC phasors, power and resonance", "ec6-phasors", "ec6-power", "ec8-power", "ec7-series", "ec7-parallel-q"),
        idea("node and mesh with a dependent source", "ec3-nodal"),
        idea("system properties and convolution", "sg1-system-properties", "sg2-convolution", "sg2-causality-stability"),
        idea("Fourier series and rms", "sg1-average-rms", "sg3-series", "sg3-symmetry", "fourier-series-symmetry-periodicity-55"),
        idea("Fourier transform, filters and sampling", "sg4-transform", "sg4-properties", "sg4-filters", "sg6-sampling"),
        idea("time response, damping and steady state error", "ct2-first-order", "ct2-second-order", "ct2-specs", "ct2-steady-state-error"),
        idea("Bode, Nyquist and margins", "ct5-basics", "ct5-bode", "ct5-nyquist", "ct5-margins"),
        idea("DC machine EMF and speed", "em2-motor", "em2-generators"),
        idea("transformer", "em3-principle", "em3-no-load", "em3-equivalent", "em3-regulation", "em3-efficiency", "em4-connections", "em4-auto",
            "transformers-3-phase-connections-vector-groups-146"),
        idea("induction motor slip and power", "em6-slip-power"),
        idea("synchronous machine", "em8-regulation", "em9-power-angle", "em9-v-curves"),
        idea("choppers", "pe4-buck", "pe4-boost", "pe4-buck-boost"),
        idea("rectifiers and converters", "pe2-single-phase", "pe2-three-phase", "pe3-half-wave", "pe3-single-phase", "pe3-input-pf", "pe3-three-phase"),
        idea("inverters", "pe5-single-phase", "pe5-three-phase", "pe5-pwm"),
        idea("faults with sequence networks", "ps14-components", "ps14-sequence-impedances", "ps14-faults", "ps14-grounding"),
        idea("Y bus and load flow", "ps9-ybus", "ps9-nr"),
        idea("power transfer and stability", "ps7-power-flow", "ps12-swing", "ps12-equal-area"),
        idea("op-amp", "ad7-circuits"),
        idea("transistor (BJT and MOSFET)", "ad6-bjt", "ad6-mosfet-feedback"),
        idea("Coulomb, Gauss and potential", "ef1-coulomb-field", "ef1-gauss", "ef1-potential"));

    private static RepeatedIdea idea(String name, String... topics) { return new RepeatedIdea(name, Set.of(topics)); }
}
