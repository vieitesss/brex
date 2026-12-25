This is a Blood package (`package.blood` + `.blood` files).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib signatures, and `blood guide list` for all topics.
After edits run `mise exec -- blood check`, `mise exec -- blood lint brex` and `mise exec -- blood test`; lint must report 0 findings.
Run every Blood command through `mise exec --`: a long-lived shell can keep an older version on `PATH`.
