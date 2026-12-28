package com.rajdeep.powerprep.mocktest;

import com.fasterxml.jackson.annotation.JsonUnwrapped;

/** A question of a finished test solved again on its result page: the new answer with its solution, the new count and where it stands in the mistakes now. */
public record Reattempt(@JsonUnwrapped PreparedAnswer answer, Revisit revisit, MistakeLevel level) {}
