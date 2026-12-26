import * as Gole from "@gole-number-system/gole-core";

const inputs = [
    "123456",
    "123",
    "7",
    "0007",
    "0",
    "0000",
    "987654321",
    "abc",
    "",
    "-123"
];

for (const input of inputs) {
    try {
        const converted = Gole.toGole(input);

        console.log({
            input,
            converted,
            pairs: Gole.golePairs(input),
            count: Gole.goleCount(input),
            restored: Gole.fromGole(converted)
        });
    } catch (error) {
        console.log({
            input,
            error: error.message
        });
    }
}