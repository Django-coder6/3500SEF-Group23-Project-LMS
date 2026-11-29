# 4. System Modeling

System modeling uses twelve PlantUML sources: context, use case, interaction, class, activity and state views. Each answers a different question and traces to the SRS, ERD or OpenAPI. The parcel lifecycle is `registered → shelved → collected`; the original seven states described courier logistics outside the SRS boundary (`CR-006`). Exceptions are a separate `open → processing → resolved` record, so a damage, loss or wrong-recipient case does not alter the parcel's physical state.

The models are not decoration. Tracing them against the contract exposed two defects (`operatorId` in the handover request, and a missing `409` for duplicate waybills), both fixed. A final reconciliation removed a Courier actor that contradicted SRS section 2.3 and marked deferred recommendation/notification flows as design options rather than as-built behavior.
