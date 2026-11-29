# 8. Software Evolution

Evolution is recorded, not remembered: 37 change records (22 implemented, 15 approved) carry before/reason/after/impact; six defects are closed with evidence; `v0.1.0` and `v0.2.0` are tagged. Classified by maintenance intent: corrective (`CR-034–036` reachability, `DEF-PARC-001/002`), adaptive (`CR-001` framework change, `CR-013` resident scope), perfective (`CR-033` idempotent handover, `CR-034` register+shelve) and preventive (`CR-012` single-sourcing, `CR-027` quality tooling).

The strongest case is `CR-028` to `CR-029`: a proposed `PENDING` slot could not be represented by the schema, so the design became "a parcel may be registered without a location". Regression is CI on every pull request; the limitation is no post-`v0.2` release and no refactoring/reengineering case beyond formatting and reachability fixes.
