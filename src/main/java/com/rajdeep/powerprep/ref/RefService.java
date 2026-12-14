package com.rajdeep.powerprep.ref;

import com.rajdeep.powerprep.common.error.BadRequestException;
import com.rajdeep.powerprep.common.error.NotFoundException;
import java.util.ArrayList;
import java.util.Collection;
import java.util.EnumMap;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.function.Function;
import org.springframework.stereotype.Service;

/** Looks up item numbers (C14, T57, Q482, M8): one at a time, or many at once for a comment full of links. */
@Service
public class RefService {
    /** Most codes one request may ask for. */
    public static final int MAX_CODES = 50;

    private final RefRepository refs;

    public RefService(RefRepository refs) { this.refs = refs; }

    public ItemRef one(String code) {
        RefCode c = RefCode.parse(code).orElseThrow(() -> new BadRequestException("not an item number: use C, T, Q or M and a number, like Q482"));
        List<ItemRef> found = many(Set.of(c));
        if (found.isEmpty()) throw new NotFoundException(c.code() + " was not found");
        return found.get(0);
    }

    /** The items found, in the order asked; codes that point to nothing are left out. */
    public List<ItemRef> many(Collection<RefCode> codes) {
        Map<ItemKind, List<Integer>> byKind = new EnumMap<>(ItemKind.class);
        for (RefCode c : codes) byKind.computeIfAbsent(c.kind(), k -> new ArrayList<>()).add(c.num());
        Map<String, ItemRef> found = new HashMap<>();
        byKind.forEach((kind, nums) -> lookup(kind).apply(nums).forEach(r -> found.put(r.code(), r)));
        List<ItemRef> out = new ArrayList<>();
        for (RefCode c : codes) {
            ItemRef r = found.get(c.code());
            if (r != null) out.add(r);
        }
        return out;
    }

    private Function<Collection<Integer>, List<ItemRef>> lookup(ItemKind kind) {
        return switch (kind) {
            case CHAPTER -> refs::chapters;
            case TOPIC -> refs::topics;
            case QUESTION -> refs::questions;
            case MOCK -> refs::mocks;
        };
    }
}
