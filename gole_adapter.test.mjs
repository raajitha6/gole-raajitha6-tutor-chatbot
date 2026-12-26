
import { test } from "node:test";
import assert from "node:assert/strict";

import {
    toGole,
    golePairs,
    goleCount,
    fromGole
} from "./gole_adapter.mjs";

test("normal conversion", () => {
    assert.equal(toGole("123456"), "123456");
    assert.deepEqual(golePairs("123456"), ["12", "34", "56"]);
    assert.equal(goleCount("123456"), 3);
    assert.equal(fromGole("123456"), "123456");
});

test("odd-length input", () => {
    assert.equal(toGole("123"), "0123");
    assert.deepEqual(golePairs("123"), ["01", "23"]);
});

test("single digit", () => {
    assert.equal(toGole("7"), "07");
});

test("leading zeros", () => {
    assert.equal(toGole("0007"), "0007");
});

test("zero", () => {
    assert.equal(toGole("0"), "00");
    assert.equal(fromGole("00"), "0");
});

test("invalid inputs are rejected", () => {
    assert.throws(() => toGole("abc"));
    assert.throws(() => toGole(""));
    assert.throws(() => toGole("-123"));
});

test("incomplete Gole pairs are rejected", () => {
    assert.throws(() => fromGole("123"));
});