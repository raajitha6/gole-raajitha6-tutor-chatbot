import {
    toGole,
    golePairs,
    goleCount,
    fromGole
} from "./gole_adapter.mjs";

try {
    const operation = process.argv[2];
    const value = process.argv[3];

    if (!operation || value === undefined) {
        throw new Error("Operation and value are required.");
    }

    let result;

    switch (operation) {
        case "toGole":
            result = toGole(value);
            break;

        case "fromGole":
            result = fromGole(value);
            break;

        case "golePairs":
            result = golePairs(value);
            break;

        case "goleCount":
            result = goleCount(value);
            break;

        default:
            throw new Error("Unsupported operation.");
    }

    console.log(JSON.stringify({
        success: true,
        result
    }));

} catch (error) {
    console.log(JSON.stringify({
        success: false,
        error: error.message
    }));

    process.exitCode = 1;
}
