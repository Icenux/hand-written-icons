// Smoke test of the npm package: resolves every entry of "exports" by the package name (self-reference),
// exactly like a project that installed it would, and checks the icon strings.
//   node src/test_package.mjs        (npm test)
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";

const PKG = "hand-written-icons";
const names = JSON.parse(readFileSync(fileURLToPath(import.meta.resolve(`${PKG}/icons.json`)), "utf8"));
const pascal = (n) => n.split("-").map((p) => p[0].toUpperCase() + p.slice(1)).join("");

const all = await import(PKG);
assert.equal(Object.keys(all).length, names.length, "index.js exports every icon");
for (const n of names) {
  const svg = all[pascal(n)];
  assert.ok(svg?.startsWith("<svg") && svg.trimEnd().endsWith("</svg>"), `${n}: SVG string`);
  assert.ok(svg.includes('stroke="currentColor"') && svg.includes('aria-hidden="true"'), `${n}: currentColor, aria-hidden`);
  assert.ok(!svg.includes("style="), `${n}: no inline style (CSP)`);
  const single = (await import(`${PKG}/icons/${n}`)).default;
  assert.equal(single, svg, `${n}: ${PKG}/icons/${n} equals the named export`);
}

const map = (await import(`${PKG}/all`)).default;
assert.deepEqual(Object.keys(map).sort(), [...names].sort(), "all.js maps every name");

for (const sub of ["style.css", "sprite.svg", "ui/arrow-left.svg", "web/sprite-color.svg", "web/sprite-symbolic.svg",
                   "web/icons.json", "icons/arrow-left"]) {
  const file = fileURLToPath(import.meta.resolve(`${PKG}/${sub}`));
  assert.ok(existsSync(file), `${PKG}/${sub} resolves to an existing file`);
}
for (const n of names) {
  const dts = fileURLToPath(import.meta.resolve(`${PKG}/icons/${n}`)).replace(/\.js$/, ".d.ts");
  assert.ok(existsSync(dts), `${n}: type declaration`);
}
assert.ok(readFileSync(fileURLToPath(import.meta.resolve(`${PKG}/style.css`)), "utf8").includes("--hw-color"), "style.css");

console.log(`OK: ${names.length} icons, all exports resolve`);
