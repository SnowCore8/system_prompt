# API Contract

This file defines contract-first practice, breaking-change detection, consumer adaptation, and version boundaries, avoiding contract drift, breaking changes flowing into released versions undetected, or consumers being silently broken. After completion, confirm that every contract change can point to an IDL diff, check result, and consumer update record.

## Contract-first and generation

- A contract is the interface definition visible to code and callers outside the repository; the machine-readable definition (OpenAPI, protobuf, GraphQL SDL, JSON Schema, or equivalent IDL) must be committed together with the service, and its diff serves as the basis for API change review.
- **Hand editing that bypasses the IDL is drift** and must be fixed in the same change.
- When the project has contract tooling, lint and diff checks must be part of the project verification entry point, and the rules file and tool versions are committed to the repository.
- **Breaking findings must not be silently passed by ignoring rules.**
- When no corresponding contract tool exists, the manual verification scope and result must be recorded.
- Semantic constraints and conditional existence that cannot be expressed in the IDL must be written into the contract document and explicitly tested.

## Breaking-change detection

- The contract diff must compare against the latest released version before merging: protobuf uses `buf breaking --against`, OpenAPI uses `oasdiff breaking`; when no corresponding tool exists, compare against a field list and record the result.
- Generated-artifact differences must compare the working tree and fail in the project's existing verification entry point; when no such entry point exists, the diff result after same-source regeneration must be recorded.
- Check names and how to run them belong to `user-testing-quality`.
- When no released version yet exists, the current contract field list must establish and record the first-version baseline as the comparison starting point for later diffs.
- Optional fields, new operations, and new error codes are compatible changes; deleting or renaming fields, changing optional to required, narrowing a type, or extending a closed enum are breaking changes, unless proven not breaking.
- Evidence for a breaking determination must come from the consumer list and contract tests against real clients; **absence of evidence that a field is used does not equal evidence that the field is unused**.

## Consumers and adaptation

- In-repository clients, generated SDKs, contract tests, examples, and documentation must be updated in the same delivery; old clients that still work must be confirmed by tests.
- For consumers outside the repository, only provide the contract and switch-over guidance and coordinate the switch-over; **do not assume they can be updated, and do not request changes to other repositories**.
- Generated interface surfaces and third-party interface surfaces must keep their shape and be isolated behind adapters, mapped to the canonical contract at the boundary and regenerated.

## Version boundaries

- Version at the boundary where change occurs: public APIs use a major-version path segment, internally coordinated IDLs use incremental evolution; use media types only when each hop preserves the media type; **do not version a single field**.
- When the user explicitly requests backward compatibility, provide a compatibility path per the global "No backward compatibility by default" rule: deprecation must provide an alternative, the RFC 9745 `Deprecation` header and the RFC 8594 `Sunset` header, switch-over guidance, and per-caller usage statistics; deprecated fields must remain supported, documented, and tested until the removal date.
- When backward compatibility is not requested, handle per the global "No backward compatibility by default" rule.

## Examples

| Approach | Example | Reason |
|---|---|---|
| Good | Contract change enters the IDL first and passes the diff check | Descriptions are not part of the contract; only checks catch drift |
| Bad | Change the implementation first, add the schema description afterward | Implementation and contract diverge before the description is added |
| Boundary | When the user explicitly requests backward compatibility, add a field beside the old one, then deprecate the old one | A transition period is kept only when compatibility is explicitly requested |

## Boundary cases

- When no released version exists or contract tooling is missing, the first-version baseline or manual verification scope must be recorded, and unexecuted items marked as unverified.
- When a consumer list or real-client test results cannot be obtained, **do not claim the change is compatible**; treat it as a breaking change.
