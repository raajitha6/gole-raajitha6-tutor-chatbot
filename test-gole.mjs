import * as Gole from "@gole-number-system/gole-core";

const input = "123456";

console.log("INPUT:", input);
console.log("toGole:", JSON.stringify(Gole.toGole(input)));
console.log("golePairs:", JSON.stringify(Gole.golePairs(input)));
console.log("goleCount:", Gole.goleCount(input));

const converted = Gole.toGole(input);
console.log("fromGole:", JSON.stringify(Gole.fromGole(converted)));

console.log("\nFunction signatures:");
for (const name of ["toGole", "golePairs", "goleCount", "fromGole"]) {
    console.log(name, "arguments:", Gole[name].length);
}
