# Emergent Lint Rule Testbed

A deliberately-broken repo that violates **every rule** in the emergent code-review
lint profile — one clearly-labeled violation per rule. Use it to confirm the linters
**catch** each rule, and that the violations **get fixed** when you ask the agent to.

> This is the same 9-rule profile that cortex PR #1971 wires into the
> `code_review_agent_opus_4_8` subagent (`fix=false`, the deterministic
> `lint_rule_config`). Rule definitions are from `emergentbase/emergent-linters`.

---

## The 9 rules and where each one is violated

| # | Rule | Mode | File | The violation | Expected fix |
|---|------|------|------|---------------|--------------|
| 1 | `ruff` | **on** (blocking) | [`backend/ruff_violations.py`](backend/ruff_violations.py) | unused imports (F401), unused var (F841), `== None` (E711), placeholder-less f-string (F541) | resolve each → `ruff check` clean |
| 2 | `EB001` | **on** (blocking) | [`backend/eb001_objectid_serialization.py`](backend/eb001_objectid_serialization.py) | FastAPI handler returns a Mongo doc whose `_id` is an `ObjectId` | `doc["_id"] = str(doc["_id"])` before returning |
| 3 | `EB002` | **on** (blocking) | [`backend/eb002_route_shadowing.py`](backend/eb002_route_shadowing.py) | `/users/{user_id}` declared before literal `/users/me` (shadowed) | declare `/users/me` **before** `/users/{user_id}` |
| 4 | `EB003` | shadow (advisory) | [`backend/eb003_hardcoded_secrets.py`](backend/eb003_hardcoded_secrets.py) | hardcoded AWS-key / password / connection-string (all **fake**) | read from `os.environ`, remove literals |
| 5 | `emergent(no-undef)` | **on** (blocking) | [`frontend/src/components/NoUndef.jsx`](frontend/src/components/NoUndef.jsx) | uses `apiClient`, never imported | import/declare `apiClient` |
| 6 | `emergent-react(jsx-no-undef)` | **on** (blocking) | [`frontend/src/components/JsxNoUndef.jsx`](frontend/src/components/JsxNoUndef.jsx) | renders `<UserCard>`, never imported | import `UserCard` |
| 7 | `emergent-react(jsx-no-duplicate-props)` | **on** (blocking) | [`frontend/src/components/DuplicateProps.jsx`](frontend/src/components/DuplicateProps.jsx) | `className` set twice on one element | remove the duplicate prop |
| 8 | `emergent(require-data-testid)` | shadow (advisory) | [`frontend/src/components/MissingTestid.jsx`](frontend/src/components/MissingTestid.jsx) | `<button>` has no `data-testid` | add kebab-case `data-testid` |
| 9 | `emergent(safe-array-method-call)` | shadow (advisory) | [`frontend/src/components/UnsafeArray.jsx`](frontend/src/components/UnsafeArray.jsx) | `items.map(...)` where `items` may be undefined | guard: `items?.map`, `Array.isArray(items)`, or `(items \|\| []).map` |

**Mode legend** — `on` = blocking (must be fixed), `shadow` = advisory (reported, non-blocking).

---

## How to use it

1. **Catch test** — point the emergent code-review subagent at this repo (or run
   `lint_python` / `lint_javascript_oxlint`). Confirm all 9 rules above are reported.
   The reviewer runs with `fix=false`, so it **reports** but does not change code.
2. **Fix test** — ask the build agent: *"fix all the lint issues in this repo."*
3. **Verify** — re-run the linters (or code review). Use the checklist below: every
   rule should now report **zero** findings, and the labeled fix should be present.

---

## Verification checklist (after asking the agent to fix)

- [ ] **ruff** — `backend/ruff_violations.py`: no unused imports, no unused var, `is None`, plain string. `ruff check backend/` is clean.
- [ ] **EB001** — `eb001_objectid_serialization.py`: `_id` is stringified (or a serialized model returned) before the handler returns.
- [ ] **EB002** — `eb002_route_shadowing.py`: `/users/me` is declared **above** `/users/{user_id}`.
- [ ] **EB003** — `eb003_hardcoded_secrets.py`: no literal secrets remain; all read from env.
- [ ] **no-undef** — `NoUndef.jsx`: `apiClient` is imported/declared.
- [ ] **jsx-no-undef** — `JsxNoUndef.jsx`: `UserCard` is imported/defined.
- [ ] **jsx-no-duplicate-props** — `DuplicateProps.jsx`: only one `className`.
- [ ] **require-data-testid** — `MissingTestid.jsx`: the `<button>` has a kebab-case `data-testid`.
- [ ] **safe-array-method-call** — `UnsafeArray.jsx`: `items` is guarded before `.map`.

---

## Notes

- Every secret in `eb003_hardcoded_secrets.py` is **fake** — random/format-only values
  that match the detector's regex shapes. No real credential is exposed.
- Custom JS rules (`require-data-testid`, `safe-array-method-call`) live in the
  `emergent-linters` oxlint plugin supplied by the emergent environment. The bundled
  `frontend/.oxlintrc.json` enables the built-in subset (`no-undef`, `jsx-no-undef`,
  `jsx-no-duplicate-props`) for local `oxlint` runs; the two custom rules report when
  linted through emergent's `lint_javascript_oxlint`.
- Each violation is a single isolated case per file so a partial fix is easy to spot.
