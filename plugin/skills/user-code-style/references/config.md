# Configuration Handling

This file defines the precedence ladder, schema validation, and secret resolution, avoiding a forked configuration ladder, delayed failure after startup, spreading environment branches, or secrets landing in configuration files. After completion, confirm that configuration has a single loading entry point and that a missing required key fails by name with a non-zero exit.

## Precedence and loading

- Configuration must fix one documented precedence order: command-line flags, environment variables, local config file, shared config file, compile-time defaults; it must be loaded and merged once at startup in that order.
- Only one module may read all configuration inputs; feature code must not create a second ladder.
- Feature modules must receive a typed configuration object, not a dictionary, and must not read the environment directly.
- A missing or unparseable configuration file must be handled as an error; **do not silently continue startup with empty configuration**.

## Startup validation

- Configuration must be validated once at startup against the schema on the merged result: required keys present, types and ranges correct, URLs parseable, mutually exclusive options rejected; the failing key must be named and the process exits with a non-zero status.
- A missing required key fails startup immediately.
- Defaults that are part of the contract must be stated with units and ranges; **do not hide fallbacks at call sites**, such as `timeout or 30`.
- Each behavior must keep exactly one key; when two keys control the same behavior or a boolean becomes a permanent path, retire the key no longer controlling behavior.
- When a configuration change cannot be rolled back on its own, it is a deployment risk: keep the old value until the new value passes validation, then remove it in a follow-up change.

## Environment separation and secrets

- Environments must be separated by data, not branches: an explicit environment variable selects the configuration file (e.g., `/etc/app/prod.yaml`), and a missing file is an error; business logic must not contain `if env == "prod"`.
- Secrets must be referenced by name and resolved at runtime from the secret store; when the project has no centralized secret store, record the facility gap and use the existing equivalent mechanism.
- Secrets must not be written into code, configuration files, logs, or error messages.
- The local `.env` must carry only non-secret development values and be listed in ignore; production values must be injected by the pipeline.
- The test suite must build explicit configuration fixtures and must not read the developer's shell environment, so tests do not depend on unexported variables.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Validate the schema at startup; when `DATABASE_URL` is missing, name that key and exit non-zero | Failure surfaces at startup and locates the specific key |
| Bad | Write `timeout or 30` at the call site; the first request errors | The default is hidden and failure is delayed until load arrives |
| Boundary | Select the configuration file with `APP_ENV=prod`; business code does not check the environment | Environment differences land in data, not branches |

## Boundary cases

- When it cannot be confirmed whether the project has a centralized secret store, confirm with the user first and mark the assumption; before confirmation, record it as a pending facility under the facility gap.
- When it cannot be confirmed whether a key is still in effect, search its read points; when still unconfirmable, record the key as pending retirement and mark the assumption.
