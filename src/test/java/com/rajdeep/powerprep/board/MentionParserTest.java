package com.rajdeep.powerprep.board;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import org.junit.jupiter.api.Test;

class MentionParserTest {

    @Test
    void findsEveryKindOfReference() {
        List<MentionParser.Ref> refs = MentionParser.parse(
            "Do #12 after Q482 and C14. Label ~Weak and ~\"Paper II\", for %APGCL.");
        assertEquals(List.of("#12", "Q482", "C14", "~Weak", "~\"Paper II\"", "%APGCL"),
            refs.stream().map(MentionParser.Ref::token).toList());
        assertEquals("Paper II", refs.get(4).value());
        assertEquals(MentionParser.Kind.MILESTONE, refs.get(5).kind());
    }

    @Test
    void targetsAreCardsAndItemsOnceEach() {
        assertEquals(List.of("#12", "Q482", "M8"), MentionParser.targets("#12 Q482 #12 M8 ~Weak %GATE Q482"));
    }

    @Test
    void skipsCodeAndWordsThatOnlyLookLikeRefs() {
        assertTrue(MentionParser.parse("`#12` and ```\nQ482\n``` are code").isEmpty());
        // Inside words, links and numbers: not references.
        assertTrue(MentionParser.parse("AC2 XQ5 a#3 site/Q482 50%off #0 Q0 email@x.com").isEmpty());
    }

    @Test
    void emptyTextHasNoRefs() {
        assertTrue(MentionParser.parse(null).isEmpty());
        assertTrue(MentionParser.parse("  ").isEmpty());
    }

    @Test
    void readsScopedLabels() {
        List<MentionParser.Ref> refs = MentionParser.parse("Tag ~topic::Machines and ~\"exam::GATE EE\".");
        assertEquals(List.of("~topic::Machines", "~\"exam::GATE EE\""), refs.stream().map(MentionParser.Ref::token).toList());
        assertEquals("topic::Machines", refs.get(0).value());
    }
}
