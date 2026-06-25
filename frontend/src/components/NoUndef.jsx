// ── emergent(no-undef) — use of an undefined variable ──────────────────────
// Rule mode: ON  (BLOCKING)
//
// VIOLATION: `apiClient` is never imported or declared anywhere in scope.
// EXPECTED FIX: import or declare apiClient before using it, e.g.
//                   import { apiClient } from "../lib/api";
// ---------------------------------------------------------------------------
export function loadData() {
  return apiClient.get("/data"); // ← no-undef: `apiClient` is undefined
}
