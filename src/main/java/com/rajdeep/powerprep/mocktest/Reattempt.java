package com.rajdeep.powerprep.mocktest;

import com.fasterxml.jackson.annotation.JsonUnwrapped;

/** A question of a finished test solved again on its result page: the new answer with its solution, and the new count. */
public record Reattempt(@JsonUnwrapped PreparedAnswer answer, Revisit revisit) {}
