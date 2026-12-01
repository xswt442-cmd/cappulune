import { spawn } from "node:child_process";
import { createServer } from "node:net";
import path from "node:path";
import { fileURLToPath } from "node:url";

const siteRoot = fileURLToPath(new URL("..", import.meta.url));
const viteBin = path.join(siteRoot, "node_modules", "vite", "bin", "vite.js");

function isPortFree(port) {
  return new Promise((resolve) => {
    const server = createServer();
    server.unref();
    server.once("error", () => resolve(false));
    server.listen(port, "127.0.0.1", () => {
      server.close(() => resolve(true));
    });
  });
}

let port = 0;
for (let candidate = 9193; candidate >= 9000; candidate -= 1) {
  if (await isPortFree(candidate)) {
    port = candidate;
    break;
  }
}

if (!port) {
  throw new Error("Ports 9000 through 9193 are all in use.");
}

console.log(`Cappulune site: http://127.0.0.1:${port}/`);

const server = spawn(
  process.execPath,
  [viteBin, "--host", "127.0.0.1", "--port", String(port), "--strictPort"],
  { cwd: siteRoot, stdio: "inherit" },
);

server.on("exit", (code) => process.exit(code ?? 0));
