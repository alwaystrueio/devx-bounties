# Cardano DevX bounty proposal

Draft for maintainer and contributor review · 9 December 2026

Five open bounties fund [evaluation frameworks for AI project maintenance](bounty-types/open/evaluation-frameworks.md). Each measures whether a coding agent can repair a project, learn from a failed check, and apply that improvement to a second project in the same domain. Open contributors can also build Docs Drift and Protocol Parameter Alert. Maintainers choose a developer task and build or improve their project’s harness in Cardano Dev Skills. See the [bounty type guide](bounty-types/README.md).

## Proposed budget

| Phase | Open work (USD) | Maintainer work (USD) | Total (USD) |
| --- | ---: | ---: | ---: |
| [Phase 1](#phase-1-proposed-allocation) | 11,000 | 14,000 | 25,000 |
| [Phase 2](#phase-2-proposed-allocation) | 9,000 | 16,000 | 25,000 |
| **Total** | **20,000** | **30,000** | **50,000** |

Amounts are proposed allocations. Confirm the scope, recipient, review route and funding before an award is posted.

## Phase 1 proposed allocation

### Open work · US$11,000

| Bounty | Proposed USD |
| --- | ---: |
| [Docs Drift](bounty-types/open/docs-drift.md) | 2,500 |
| [Protocol Parameter Alert](bounty-types/open/protocol-parameter-alert.md) | 2,500 |
| [Validator tooling evaluation](bounty-types/open/evaluation-frameworks.md#validator-tooling) | 3,000 |
| [Transaction and wallet SDK evaluation](bounty-types/open/evaluation-frameworks.md#transaction-and-wallet-sdks) | 3,000 |

### Maintainer work · US$14,000

Build or improve one reproducible developer workflow. Agree the exact task, fixture and expected result with the maintainer.

| Project | Shared brief | Proposed USD |
| --- | --- | ---: |
| [OpShin](https://github.com/OpShin/opshin) | [Validator tooling](bounty-types/maintainers/validator-tooling.md) | 1,250 |
| [Scalus](https://scalus.org/docs/get-started/ai-assisted-development) | [Validator tooling](bounty-types/maintainers/validator-tooling.md) | 1,250 |
| [Evolution SDK](https://github.com/IntersectMBO/evolution-sdk) | [Transaction and wallet SDKs](bounty-types/maintainers/transaction-and-wallet-sdks.md) | 1,500 |
| [UTxOS](https://github.com/utxos-dev/utxos-sdk) | [Transaction and wallet SDKs](bounty-types/maintainers/transaction-and-wallet-sdks.md) | 1,500 |
| [CQuisitor](https://github.com/cardananium/cquisitor) | [Transaction encoding and inspection](bounty-types/maintainers/transaction-encoding-and-inspection.md) | 1,500 |
| [Pallas](https://github.com/txpipe/pallas) | [Transaction encoding and inspection](bounty-types/maintainers/transaction-encoding-and-inspection.md) | 1,750 |
| [cardano-hw-cli](https://github.com/vacuumlabs/cardano-hw-cli) | [Transaction encoding and inspection](bounty-types/maintainers/transaction-encoding-and-inspection.md) | 1,250 |
| [Yaci Store](https://github.com/bloxbean/yaci-store) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Kupo](https://github.com/CardanoSolutions/kupo) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,250 |
| [Ogmios](https://github.com/CardanoSolutions/ogmios) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,250 |

US$1,250 covers a version-pinned workflow using an existing fixture. Kupo and Ogmios use this scope in Phase 1. US$1,500 covers an added fixture or runtime check. US$1,750 includes downstream compatibility verification.

## Phase 2 proposed allocation

### Open work · US$9,000

| Bounty | Proposed USD |
| --- | ---: |
| [Transaction encoding and inspection evaluation](bounty-types/open/evaluation-frameworks.md#transaction-encoding-and-inspection) | 3,000 |
| [Chain data and indexing evaluation](bounty-types/open/evaluation-frameworks.md#chain-data-and-indexing) | 3,000 |
| [Local devnet evaluation](bounty-types/open/evaluation-frameworks.md#local-devnets) | 3,000 |

### Maintainer work · US$16,000

#### Compatibility and regression · US$10,000

Extend a verified baseline with one reproducible compatibility, regression or failure case. A project entering in Phase 2 can start from an existing public workflow. Confirm a distinct gap for each scope.

| Project | Proposed check | Proposed USD |
| --- | --- | ---: |
| [Evolution SDK](https://github.com/IntersectMBO/evolution-sdk) | [SDK brief](bounty-types/maintainers/transaction-and-wallet-sdks.md) · Verify an agreed provider or wallet failure path. | 1,500 |
| [Pallas](https://github.com/txpipe/pallas) | [Encoding brief](bounty-types/maintainers/transaction-encoding-and-inspection.md) · Verify transaction traversal with an existing block fixture. | 1,250 |
| [cardano-hw-cli](https://github.com/vacuumlabs/cardano-hw-cli) | [Encoding brief](bounty-types/maintainers/transaction-encoding-and-inspection.md) · Verify an offline validation outcome using an existing unsigned fixture. | 1,250 |
| [Yaci Store](https://github.com/bloxbean/yaci-store) | [Indexing brief](bounty-types/maintainers/chain-data-and-indexing.md) · Check query results after a controlled rollback or indexing interruption. | 1,500 |
| [Kupo](https://github.com/CardanoSolutions/kupo) | [Indexing brief](bounty-types/maintainers/chain-data-and-indexing.md) · Check record recovery after a rollback or reconnect. | 1,500 |
| [Ogmios](https://github.com/CardanoSolutions/ogmios) | [Indexing brief](bounty-types/maintainers/chain-data-and-indexing.md) · Check the RPC response after a controlled reconnect or supported version change. | 1,500 |
| [Dolos](https://github.com/txpipe/dolos) | [Indexing brief](bounty-types/maintainers/chain-data-and-indexing.md) · Verify startup and one read query with an agreed fixture. | 1,500 |

Dolos is conditional on maintainers confirming scope and capacity. Coordinate it with Pallas so each award has distinct evidence.

#### Autonomous maintenance

Reserve **US$6,000 for up to four maintainer awards of US$1,500 each**. Select projects with a working baseline, a reproducible category check, and a maintainer ready to own the automation. An existing harness can establish the baseline.

Demonstrate one routine from an agreed release, dependency change, or other upstream trigger through a verified proposed update. The routine detects the stale guidance, pin or fixture, runs the checks, and presents the evidence and proposed change for review. Use the [shared autonomous maintenance checks](bounty-types/README.md#autonomous-maintenance) and the examples in the relevant maintainer brief. Assign rewards after the baseline and scope are confirmed.

## Alternate scopes

Review eligible teams with recorded replies first, then use the scoring matrix within the relevant category. Confirm an active project and a distinct scope. Projects maintained directly by Input Output are excluded.

| Candidate | Scope to validate |
| --- | --- |
| [Koios](https://github.com/cardano-community/koios-artifacts) | Versioned query or compatibility check under the [indexing brief](bounty-types/maintainers/chain-data-and-indexing.md). |
| [Cardanoscan Python SDK](https://github.com/StricaHQ/cardanoscan-python) | Confirm current SDK maintenance and a distinct query workflow under the [indexing brief](bounty-types/maintainers/chain-data-and-indexing.md). |
| [Tx3](https://github.com/tx3-lang/tx3) | Confirm a transaction-building compatibility case under the [SDK brief](bounty-types/maintainers/transaction-and-wallet-sdks.md). |
| [Cardano Multiplatform Lib](https://github.com/dcSpark/cardano-multiplatform-lib) | Confirm a serialization gap under the [encoding brief](bounty-types/maintainers/transaction-encoding-and-inspection.md). |
| [Dingo](https://github.com/blinklabs-io/dingo) | Confirm a lifecycle or configuration case under the [local devnets brief](bounty-types/maintainers/local-devnets.md). |
| [Aiken Design Patterns](https://github.com/Anastasia-Labs/aiken-design-patterns) | Confirm a distinct workflow under the [validator brief](bounty-types/maintainers/validator-tooling.md). |

Alternate scopes use available maintainer allocations after review. Issue Triage and Shared Workflow Check remain [open brief ideas](bounty-types/README.md#future-open-bounty-ideas).

## From proposal to issue

1. For open evaluations, agree the shared host, reviewer and category scope. Contributors can use public releases and fixtures regardless of whether the demonstration projects take a maintainer bounty.
2. For maintainer work, agree an unmet task, upstream issue, version, fixture and expected result with the responsible maintainer. Confirm eligibility and review any shortlist or participation exceptions before approving the scope.
3. Track the approved scope with the [bounty issue template](.github/ISSUE_TEMPLATE/bounty.yml). Record funding approval, the reproducible check and the independent review.
