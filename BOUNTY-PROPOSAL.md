# Cardano DevX bounty proposal

Draft for maintainer review · 1 December 2026

Phase 1 builds or improves each project’s developer harness in Cardano Dev Skills. Phase 2 extends it with a maintenance or compatibility case. [Phase 3](#phase-3-autonomous-maintenance) proposes a demonstrated way for maintainers to keep the harness current automatically. Phases 1 and 2 each include two [open bounty proposals](bounty-types/README.md#open-bounties) for shared developer tooling.

Use the same [bounty type guide](bounty-types/README.md) across projects. For example, each off-chain SDK gets guidance for its own tool, and each uses a test ADA payment to demonstrate that its harness works. The maintainer selects the supported version, fixture and SDK step when scoping the upstream issue.

## Phase 1 proposed allocation

| Project or shared proposal | Bounty type | Proposed USD |
| --- | --- | ---: |
| [Aiken](https://github.com/aiken-lang/aiken) | [Validator tooling](bounty-types/maintainers/validator-tooling.md) | 1,250 |
| [OpShin](https://github.com/OpShin/opshin) | [Validator tooling](bounty-types/maintainers/validator-tooling.md) | 1,250 |
| [Scalus](https://scalus.org/docs/get-started/ai-assisted-development) | [Validator tooling](bounty-types/maintainers/validator-tooling.md) | 1,250 |
| [Evolution SDK](https://github.com/IntersectMBO/evolution-sdk) | [Transaction and wallet SDKs](bounty-types/maintainers/transaction-and-wallet-sdks.md) | 1,500 |
| [UTxOS](https://github.com/utxos-dev/utxos-sdk) | [Transaction and wallet SDKs](bounty-types/maintainers/transaction-and-wallet-sdks.md) | 1,500 |
| [CQuisitor](https://github.com/cardananium/cquisitor) | [Transaction encoding and inspection](bounty-types/maintainers/transaction-encoding-and-inspection.md) | 1,500 |
| [Pallas](https://github.com/txpipe/pallas) | [Transaction encoding and inspection](bounty-types/maintainers/transaction-encoding-and-inspection.md) | 1,750 |
| [Yaci Store](https://github.com/bloxbean/yaci-store) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Kupo](https://github.com/CardanoSolutions/kupo) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Ogmios](https://github.com/CardanoSolutions/ogmios) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Koios](https://github.com/cardano-community/koios-artifacts) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Cardanoscan API](https://github.com/StricaHQ/cardanoscan-python) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| Docs Drift | [Docs Drift](bounty-types/open/docs-drift.md) | 3,000 |
| Protocol Parameter Alert | [Protocol Parameter Alert](bounty-types/open/protocol-parameter-alert.md) | 3,000 |
| **Proposed subtotal** | **12 project proposals and 2 shared proposals** | **23,500** |
| Unassigned | [Dolos is first to scope](#replacement-candidates) | 1,500 |
| **Phase budget** | | **25,000** |

Project proposals total **US$17,500** and shared proposals total **US$6,000**. The US$1,250 project estimate assumes an existing fixture. US$1,500 covers a new fixture or an extra runtime check. US$1,750 includes downstream compatibility verification. Each proposed amount is subject to scope and funding approval.

## Phase 2 proposed allocation

For each project, use the follow-up guidance in the linked brief. Agree one change to test and a result the reviewer can reproduce. For projects joining in Phase 2, pin an existing upstream baseline.

| Project or shared proposal | Bounty type | Proposed USD |
| --- | --- | ---: |
| [Aiken](https://github.com/aiken-lang/aiken) | [Validator tooling](bounty-types/maintainers/validator-tooling.md) | 1,750 |
| [OpShin](https://github.com/OpShin/opshin) | [Validator tooling](bounty-types/maintainers/validator-tooling.md) | 1,500 |
| [Scalus](https://scalus.org/docs/get-started/ai-assisted-development) | [Validator tooling](bounty-types/maintainers/validator-tooling.md) | 1,500 |
| [Evolution SDK](https://github.com/IntersectMBO/evolution-sdk) | [Transaction and wallet SDKs](bounty-types/maintainers/transaction-and-wallet-sdks.md) | 1,500 |
| [UTxOS](https://github.com/utxos-dev/utxos-sdk) | [Transaction and wallet SDKs](bounty-types/maintainers/transaction-and-wallet-sdks.md) | 1,500 |
| [Pallas](https://github.com/txpipe/pallas) | [Transaction encoding and inspection](bounty-types/maintainers/transaction-encoding-and-inspection.md) | 1,250 |
| [cardano-hw-cli](https://github.com/vacuumlabs/cardano-hw-cli) | [Transaction encoding and inspection](bounty-types/maintainers/transaction-encoding-and-inspection.md) | 1,250 |
| [Yaci Store](https://github.com/bloxbean/yaci-store) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Kupo](https://github.com/CardanoSolutions/kupo) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Ogmios](https://github.com/CardanoSolutions/ogmios) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Koios](https://github.com/cardano-community/koios-artifacts) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Cardanoscan API](https://github.com/StricaHQ/cardanoscan-python) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 |
| [Dingo](https://github.com/blinklabs-io/dingo) | [Local devnets](bounty-types/maintainers/local-devnets.md) | 1,500 |
| Issue Triage | [Issue Triage](bounty-types/open/issue-triage.md) | 2,000 |
| Shared Workflow Check | [Shared Workflow Check](bounty-types/open/shared-workflow-check.md) | 2,000 |
| **Proposed subtotal** | **13 project proposals and 2 shared proposals** | **23,250** |
| Unassigned | [Tx3 or Cardano Multiplatform Lib](#replacement-candidates) | 1,750 |
| **Phase budget** | | **25,000** |

Phase 2 proposes **US$19,250** for project work and **US$4,000** for shared work. The **US$50,000** budget across Phases 1 and 2 includes **US$46,750** in proposals and **US$3,250** unassigned. Dingo remains conditional on scope validation and a separate selection decision. Shared Workflow Check is an optional proposal within the Phase 2 total. Each amount is subject to scope and funding approval.

## Phase 3 autonomous maintenance

For a maintainer bounty, demonstrate a routine that detects an agreed change, runs the harness checks, and prepares and verifies a proposed update for review. For example, a compiler release can trigger a validator fixture run and a draft update to the version pin or Cardano Dev Skills guidance.

Use the [shared Phase 3 checks](bounty-types/README.md#phase-3--demonstrate-autonomous-maintenance) and the demonstration in the relevant maintainer brief. Phase 3 scopes require separate funding approval.

## Replacement candidates

Scope the candidates below against the available phase budget. Confirm a distinct gap, maintainer capacity, a reviewer and funding approval before assigning funds.

| Phase | Candidate | Bounty type | Suggested USD | Scoping priority |
| --- | --- | --- | ---: | --- |
| 1 | [Dolos](https://github.com/txpipe/dolos) | [Chain data and indexing](bounty-types/maintainers/chain-data-and-indexing.md) | 1,500 | Scope first. Demonstrate startup and one read query with a new fixture. |
| 2 | [Tx3](https://github.com/tx3-lang/tx3) | [Transaction and wallet SDKs](bounty-types/maintainers/transaction-and-wallet-sdks.md) | 1,250–1,500 | Scope first for transaction building. Check one compatibility change and use the higher estimate if a new fixture or runtime check is needed. |
| 2 | [Cardano Multiplatform Lib](https://github.com/dcSpark/cardano-multiplatform-lib) | [Transaction encoding and inspection](bounty-types/maintainers/transaction-encoding-and-inspection.md) | 1,500 | Alternative for the same opening. Confirm a Rust/JS serialization gap with a scope distinct from Pallas and CQuisitor. |
| 1 or 2 | [Aiken Design Patterns](https://github.com/Anastasia-Labs/aiken-design-patterns) | [Validator tooling](bounty-types/maintainers/validator-tooling.md) | 1,250–1,500 | Validator fallback if OpShin's scope cannot be confirmed. Check that the proposed work is distinct from existing Aiken work. |

Choose one Phase 2 option and retain any unused balance. When scoping with TxPipe, keep Dolos focused on startup and querying and Pallas on transaction decoding.

## From proposal to issue

1. Confirm eligibility and a current gap. Use the scoring matrix to order eligible candidates and give priority to teams that have responded. Check that the proposed work is distinct from existing work or funded scopes.
2. Use the linked bounty type to agree the upstream issue, version, fixture, command and expected result. Record the problem, checks and definition of done. Get upstream maintainer confirmation and agree who will review the result independently.
3. Track each approved scope using the [Bounty issue template](.github/ISSUE_TEMPLATE/bounty.yml) and link the upstream issue that will host the bounty. Use the agreed checks to record delivery evidence.
