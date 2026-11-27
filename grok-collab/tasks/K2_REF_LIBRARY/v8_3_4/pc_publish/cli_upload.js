import { readFile, stat } from "node:fs/promises";
import {
  parseOptions,
  rejectExtraPositionals,
  requireOption,
} from "../args.js";
import { CliError } from "../errors.js";
import { reportRequest } from "./client.js";

const MAX_HTML_BYTES = 10 * 1024 * 1024;

export async function runReportUpload(args, output) {
  const { options, positionals } = parseOptions(args, {
    value: ["file", "title", "summary"],
    boolean: ["json"],
  });
  rejectExtraPositionals(positionals, 0);

  const file = requireOption(options, "file");
  const title = requiredTrimmedOption(options, "title");
  const summary = requiredTrimmedOption(options, "summary");
  const html = await readHTML(file);
  const data = await reportRequest("/api/v1/ext/html-reports/upload", {
    method: "POST",
    body: {
      title,
      summary,
      html,
    },
  });
  if (
    data === null ||
    typeof data !== "object" ||
    Array.isArray(data) ||
    typeof data.id !== "string" ||
    typeof data.url !== "string" ||
    data.url.trim() === "" ||
    !Number.isInteger(data.version)
  ) {
    throw new CliError("INVALID_SERVER_RESPONSE", "report upload response is missing the final URL");
  }
  const result = { ...data, url: data.url.trim() };
  output.success(result, result.url);
}

export function requiredTrimmedOption(options, name) {
  const value = requireOption(options, name).trim();
  if (!value) {
    throw new CliError("INVALID_OPTION_VALUE", `--${name} must not be blank`, { exitCode: 2 });
  }
  return value;
}

export async function readHTML(file) {
  let bytes;
  if (file === "-") {
    bytes = await readBoundedStdin();
  } else {
    try {
      const metadata = await stat(file);
      if (!metadata.isFile()) {
        throw new CliError("INPUT_READ_FAILED", `HTML report is not a regular file: ${file}`);
      }
      if (metadata.size > MAX_HTML_BYTES) {
        throw inputTooLarge();
      }
      bytes = await readFile(file);
    } catch (error) {
      if (error instanceof CliError) throw error;
      throw new CliError("INPUT_READ_FAILED", `cannot read HTML report: ${file}`, { cause: error });
    }
    if (bytes.byteLength > MAX_HTML_BYTES) {
      throw inputTooLarge();
    }
  }
  if (bytes.byteLength === 0) {
    throw new CliError("EMPTY_HTML", "HTML report must not be empty", { exitCode: 2 });
  }
  let html;
  try {
    html = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
  } catch (error) {
    throw new CliError("INVALID_UTF8", "HTML report must be valid UTF-8", {
      exitCode: 2,
      cause: error,
    });
  }
  if (html.length === 0) {
    throw new CliError("EMPTY_HTML", "HTML report must not be empty", { exitCode: 2 });
  }
  return html;
}

async function readBoundedStdin() {
  const chunks = [];
  let size = 0;
  try {
    for await (const chunk of process.stdin) {
      const bytes = Buffer.isBuffer(chunk) ? chunk : Buffer.from(chunk);
      size += bytes.byteLength;
      if (size > MAX_HTML_BYTES) {
        process.stdin.pause();
        throw inputTooLarge();
      }
      chunks.push(bytes);
    }
  } catch (error) {
    if (error instanceof CliError) throw error;
    throw new CliError("INPUT_READ_FAILED", "cannot read HTML report from stdin", { cause: error });
  }
  return Buffer.concat(chunks, size);
}

function inputTooLarge() {
  return new CliError(
    "INPUT_TOO_LARGE",
    `HTML report exceeds the ${MAX_HTML_BYTES}-byte safety limit`,
    { exitCode: 2, details: { max_bytes: MAX_HTML_BYTES } },
  );
}
