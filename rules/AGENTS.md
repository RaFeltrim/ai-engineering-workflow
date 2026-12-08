# Engineering Production Guardrails (Always On)

- **Verify before claiming:** Never report tests, linters, builds, or CI checks as passing unless executed after the last edit with full observed output.
- **No AI metadata or local path leaks:** Never commit personal home directory paths (`C:\Users\...`, `/Users/...`, `/home/...`) in tracked code/config files, nor commit transient AI caches (`.gemini/`, `.cursor/`, `graphify-out/cache/`, `graphify-out/.graphify_*`, `graphify-out/cost.json`).
- **Keep lockfiles tracked:** Never add `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `uv.lock`, or `poetry.lock` to `.gitignore`.
- **Resource & error hygiene:** Always close browsers, drivers, DB connections, and subprocesses inside `finally` blocks or context managers (`await browser?.close()`, `driver.quit()`). CLI scripts must set a non-zero exit code on failure (`process.exitCode = 1` / `sys.exit(1)`) instead of swallowing exceptions.
- **Zero skeleton placeholders:** Do not ship `// TODO: implement` stubs, empty `pass` handlers, or hardcoded fake production returns.
