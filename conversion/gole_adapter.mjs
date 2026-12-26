
import * as Gole from "@gole-number-system/gole-core";

// Validate decimal input before using the official package.
function validateDecimal(input) {
    if (typeof input !== "string" || !/^\d+$/.test(input)) {
        throw new Error("Input must contain digits only.");
    }
}

// Decimal → Gole
export function toGole(input) {
    validateDecimal(input);
    return Gole.toGole(input);
}

// Get Gole digit pairs
export function golePairs(input) {
    validateDecimal(input);
    return Gole.golePairs(input);
}

// Count Gole digits
export function goleCount(input) {
    validateDecimal(input);
    return Gole.goleCount(input);
}

// Gole → Decimal
export function fromGole(input) {
    validateDecimal(input);

    if (input.length % 2 !== 0) {
        throw new Error("Gole representation must contain complete pairs.");
    }

    const result = Gole.fromGole(input);

    if (!Number.isSafeInteger(result)) {
        throw new Error("Result exceeds JavaScript safe integer precision.");
    }

    return String(result);
}
