import { servedBytes } from "./serve.mjs";

const paths = process.argv.slice(2);
const sources = await Promise.all(paths.map(async path => [path, (await servedBytes(path)).toString("utf8")]));
process.stdout.write(JSON.stringify(Object.fromEntries(sources)));
