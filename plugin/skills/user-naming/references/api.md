# API and Serialization Naming

This file defines the name forms of HTTP resources, paths, JSON keys, error codes, and amount, ratio, and duration fields, avoiding mixed key casing within one schema, unstable error codes, and amount or ratio semantics not judgeable from the name. After completion, confirm the same schema keeps one key style, every failure reason maps to one registered error code, and amount and ratio units are readable from the name or documentation.

## Resources and paths

- HTTP resources must use plural nouns, and paths use kebab-case, e.g. `/v1/order-items`.
- Query parameters must use snake_case, e.g. `created_after`.
- RPC methods and GraphQL fields must follow their protocol's naming habits: method names use verbs, field names use camelCase.

## Fields and error codes

- Each schema picks one JSON key casing (either camelCase or snake_case); **the same schema must not mix them**.
- At the boundary, JSON keys must be mapped to the code's casing; **do not keep the other casing at the code layer**.
- Identifiers in code must be written as `<Entity>Id`, and HTTP JSON resources map per the schema's chosen casing: snake_case uses `<entity>_id`, `<event>_at`, `<quantity>_ms`, `<thing>_count`; camelCase uses `entityId`, `eventAt`, `quantityMs`, `thingCount`.
- Amount fields must be stored as integers in the smallest currency unit and reflect the unit in the name (snake_case uses `<amount>_cents`, camelCase uses `<amount>Cents`), with a currency field alongside.
- Ratio fields use `_ratio` (range 0 to 1) or `_pct` (range 0 to 100) in snake_case schemas, and `<field>Ratio` or `<field>Pct` in camelCase schemas; the range is written into the name or documentation.
- Error codes must be stable, one code per reason, using machine-readable forms like `E_SYNC`.
- The catalog of outward error codes is decided by `user-api-data`'s contract; this file only decides the code's name form.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | snake_case schema: `order_id`, `amount_cents`, `discount_ratio`, `latency_ms` | Casing consistent within the schema; units and ranges visible |
| Bad | The same response contains both `orderId` and `created_at` | One schema mixes two key casings |
| Boundary | camelCase schema: `entityId`, `eventAt`, `quantityMs` | Uses the other casing but internally consistent; still mapped at the boundary |

## Boundary cases

- When schema casing or the outward contract catalog cannot be confirmed, check existing schemas and contract documentation first; when still unconfirmable, mark the assumption in the delivery and request confirmation; **do not silently mix the two casings**.
