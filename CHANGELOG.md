# Changelog

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

### Fixed
- `skills/brainstorming/scripts/task-done`: Fixed shell builtin handling so commands like `exit 0` and `exit 1` are properly executed and their exit codes are correctly recorded as pass/fail instead of "command not found" / fail

## 1.1.1 — work-in-progress checkpoint

### Fixed
- `skills/brainstorming/scripts/task-done`: Fixed `--` separator handling so it doesn't appear in ledger line command display; `--` is now properly stripped before capturing the command arguments

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

# CHANGELOG

## [0.1.0] - 2026-12-11

### Added
- **Plan Executor Skill** (`plan-executor`): YAML plan parsing and sequential task execution
- Fixed `task-done` ledger result recording (addresses issue #2342): now records `pass`/`fail` based on exit status instead of just `# duration_ms`
- CLI: `lumen plan execute <plan-file>` with `--dry-run` mode
- FastAPI skeleton with `/` endpoint

### Changed
- `skills/brainstorming/scripts/task-done`: Rewrote to record exit status result in ledger line

### Fixed
- Issue #2342: `task-done` no longer records `# duration_ms` as the test result for `node --test` runs; instead records `-> pass` or `-> fail` based on actual exit code
- `skills/brainstorming/scripts/task-done`: Fixed `--` separator handling so it doesn't appear in ledger line command display; `--` is now properly stripped before capturing the command arguments

### Tests
- `tests/test_executor.py`: 5 unit tests, all passing

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
