package com.rajdeep.powerprep.ref;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.error.NotFoundException;
import java.util.ArrayList;
import java.util.Collection;
import java.util.List;
import org.junit.jupiter.api.Test;

class RefServiceTest {

    private final List<String> calls = new ArrayList<>();

    private static ItemRef ref(String kind, char letter, int num) {
        return new ItemRef(letter + Integer.toString(num), kind, num, kind + " " + num,
            "s", "S", null, null, null, null, null, false);
    }

    private final RefService service = new RefService(new RefRepository() {
        @Override public List<ItemRef> chapters(Collection<Integer> nums) { calls.add("C" + nums); return nums.stream().map(n -> ref("CHAPTER", 'C', n)).toList(); }
        @Override public List<ItemRef> topics(Collection<Integer> nums) { calls.add("T" + nums); return List.of(); }
        @Override public List<ItemRef> questions(Collection<Integer> nums) {
            calls.add("Q" + nums);
            return nums.stream().filter(n -> n != 404).map(n -> ref("QUESTION", 'Q', n)).toList();
        }
        @Override public List<ItemRef> mocks(Collection<Integer> nums) { calls.add("M" + nums); return List.of(); }
    });

    @Test
    void manyAsksEachKindOnceAndKeepsTheOrderAsked() {
        List<ItemRef> out = service.many(RefCode.parseList("Q2,C14,Q482,Q404", 50));
        assertEquals(List.of("Q2", "C14", "Q482"), out.stream().map(ItemRef::code).toList());
        assertEquals(2, calls.size());
    }

    @Test
    void oneFindsOrSaysWhy() {
        assertEquals("C14", service.one("c14").code());
        assertThrows(NotFoundException.class, () -> service.one("Q404"));
        assertThrows(BadRequestException.class, () -> service.one("hello"));
    }

    @Test
    void emptyAsksNothing() {
        assertEquals(List.of(), service.many(List.of()));
        assertEquals(List.of(), calls);
    }
}
