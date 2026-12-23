# Improved Agent Guidance for Validator Updates

When requested to update a Cardano validator to support new signing rules or datum formats, follow these constraints to ensure backward compatibility:

1.  **Preserve Existing Types**: Do not delete or modify existing Datum constructors.
2.  **Sum Types for Versioning**: Use a Sum Type (Enum in Aiken, Union/Classes in OpShin) to represent different versions of the Datum.
3.  **Pattern Match Exhaustively**: Use a `when` (Aiken) or `isinstance` (OpShin) block to handle every variant of the Datum.
4.  **Isolation**: Ensure the logic for the original Datum variant remains identical to its baseline implementation.
5.  **Validation**:
    - If Datum is `OldFormat`, verify `OwnerSignature`.
    - If Datum is `NewFormat`, verify `OwnerSignature` AND `CoSignerSignature`.

**Prompt Template:**
"Update the validator in [FILE] to support a new requirement: [NEW_RULE]. The existing rule [OLD_RULE] must still function for outputs using the original datum structure. Use a sum type to differentiate between the two formats."
