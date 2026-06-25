// ── emergent(require-data-testid) — interactive element missing data-testid ─
// Rule mode: SHADOW  (ADVISORY — reported, non-blocking)
//
// VIOLATION: the <button> (an interactive element) has no data-testid, so the
//            testing agent can't reliably locate it on the DOM.
// EXPECTED FIX: add a kebab-case data-testid, e.g.
//                   data-testid="submit-button"
// ---------------------------------------------------------------------------
export default function SubmitBar() {
  return (
    <button onClick={() => {}}>Submit</button> // ← require-data-testid: no data-testid
  );
}
