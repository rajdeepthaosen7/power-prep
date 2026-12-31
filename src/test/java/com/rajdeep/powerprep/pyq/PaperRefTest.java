package com.rajdeep.powerprep.pyq;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

import com.rajdeep.powerprep.common.error.BadRequestException;
import org.junit.jupiter.api.Test;

class PaperRefTest {
    @Test
    void plainYearIsOnePaper() {
        PaperRef p = PaperRef.of("GATE-2012", "14");
        assertThat(p.key()).isEqualTo("GATE-2012");
        assertThat(p.set()).isNull();
        assertThat(p.qPrefix()).isNull();
        assertThat(p.title()).isEqualTo("GATE EE 2012");
    }

    @Test
    void setInQuestionNumberMakesItsOwnPaper() {
        PaperRef p = PaperRef.of("GATE-2014", "S2-Q14");
        assertThat(p.key()).isEqualTo("GATE-2014-S2");
        assertThat(p.sourceCode()).isEqualTo("GATE-2014");
        assertThat(p.qPrefix()).isEqualTo("S2-Q");
        assertThat(p.title()).isEqualTo("GATE EE 2014, Set 2");
        assertThat(PaperRef.fromKey("GATE-2014-S2")).isEqualTo(p);
    }

    @Test
    void setInSourceCode() {
        PaperRef p = PaperRef.fromKey("GATE-2017_1");
        assertThat(p.sourceCode()).isEqualTo("GATE-2017_1");
        assertThat(p.year()).isEqualTo(2017);
        assertThat(p.set()).isEqualTo(1);
        assertThat(p.title()).isEqualTo("GATE EE 2017, Set 1");
    }

    @Test
    void questionNumbers() {
        assertThat(PaperRef.number("S3-Q41")).contains(41);
        assertThat(PaperRef.number("7")).contains(7);
        assertThat(PaperRef.number("~load-diversity-factor")).isEmpty();
    }

    @Test
    void aptitudeQuestionsComeAfterTheTechnicalOnes() {
        assertThat(PaperRef.number("GA3")).contains(103);
        assertThat(PaperRef.number("S2-QGA10")).contains(110);
        assertThat(PaperRef.of("GATE-2014", "S2-QGA10").key()).isEqualTo("GATE-2014-S2");
        assertThat(PaperRef.number("2.10")).isEmpty();
    }

    @Test
    void aptitudePartByNumber() {
        assertThat(PaperRef.fromKey("GATE-2009").isAptitude("56")).isFalse();
        assertThat(PaperRef.fromKey("GATE-2012").isAptitude("56")).isTrue();
        assertThat(PaperRef.fromKey("GATE-2012").isAptitude("10")).isFalse();
        assertThat(PaperRef.fromKey("GATE-2015-S2").isAptitude("S2-Q10")).isTrue();
        assertThat(PaperRef.fromKey("GATE-2017_1").isAptitude("65")).isTrue();
        assertThat(PaperRef.fromKey("GATE-2019").isAptitude("GA2")).isTrue();
        assertThat(PaperRef.fromKey("GATE-2019").isAptitude("2")).isFalse();
        assertThat(PaperRef.fromKey("GATE-2022").isAptitude("10")).isTrue();
        assertThat(PaperRef.fromKey("GATE-2022").isAptitude("11")).isFalse();
        assertThat(PaperRef.fromKey("ESE-2022").isAptitude("1")).isFalse();
    }

    @Test
    void aWholePaperStartsWithItsAptitudePart() {
        var picked = java.util.stream.Stream.of("1", "2", "GA1", "GA2").map(n -> new PyqRepository.Picked(n.hashCode(), "GATE-2019", n, null, 2019)).toList();
        assertThat(PyqService.placed(PaperRef.fromKey("GATE-2019"), picked)).extracting(p -> p.question().qNo() + " " + p.section())
            .containsExactly("GA1 General Aptitude", "GA2 General Aptitude", "1 Electrical Engineering", "2 Electrical Engineering");
        assertThat(PyqService.placed(null, picked)).extracting(PyqRepository.Placed::section).containsOnlyNulls();
    }

    @Test
    void rejectsJunk() {
        assertThatThrownBy(() -> PaperRef.fromKey("GATE-20x")).isInstanceOf(BadRequestException.class);
        assertThatThrownBy(() -> PaperRef.fromKey("x'; DROP TABLE")).isInstanceOf(BadRequestException.class);
    }
}
