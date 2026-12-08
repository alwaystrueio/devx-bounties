# Evaluation frameworks

Each category is a separate **US$3,000 open bounty**. Build a reusable evaluation for a developer task in two public tools from that category. A contributor can propose the tools, versions, fixtures and implementation.

## Scope and review

- Agree a shared host repository and reviewer using the [bounty issue template](../../.github/ISSUE_TEMPLATE/bounty.yml). Obtain maintainer confirmation from the host that will accept and review the contribution.
- Use public releases, guidance and fixtures from the demonstration tools. Run through the shared host without relying on a contribution, account or commitment from the teams whose tools are evaluated.
- Agree one runner interface and result format across all categories. Each award adds its category checks and tool configurations. Share setup, result reporting and reusable fixtures where appropriate.
- Pin the versions and give a reviewer one documented command. Record the task attempted, expected and actual result, and any setup blocker. Show the same category check on two tools and include one controlled failure that the reviewer can replay.
- If a chosen tool is blocked, record the blocker and use an alternate public tool to complete the two demonstrations. Use a clean checkout and test inputs for a reproducible review.

## Validator tooling

Compile and evaluate a pinned validator example. Check that the expected input passes and that a rejected input gives the expected result or diagnostic.

## Transaction and wallet SDKs

Build a test ADA payment with a mocked provider or wallet. Check the recipient, lovelace amount and outcome of the SDK step.

## Transaction encoding and inspection

Decode a known transaction and compare agreed fields with expected values. Verify the diagnostic for one invalid or unsupported input.

## Chain data and indexing

Query a known transaction or UTxO using pinned data. Check the returned record and the result for a missing record.

## Local devnets

Start a version-pinned devnet, verify readiness and submit a test transaction. Check that it appears through the documented query path.

## Definition of done

Link the accepted change at the shared host, the two tool configurations, the commands and expected outputs, and the reviewer’s replay record. The result format must distinguish a passed check, a failed assertion and a setup blocker.
