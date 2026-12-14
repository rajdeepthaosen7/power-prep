package com.rajdeep.powerprep.ref;

import java.util.Collection;
import java.util.List;

public interface RefRepository {
    List<ItemRef> chapters(Collection<Integer> nums);
    List<ItemRef> topics(Collection<Integer> nums);
    List<ItemRef> questions(Collection<Integer> nums);
    /** Published tests only, and never a test that a user made. */
    List<ItemRef> mocks(Collection<Integer> nums);
}
