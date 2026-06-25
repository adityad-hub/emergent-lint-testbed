// ── emergent-react(jsx-no-duplicate-props) — duplicate prop on an element ───
// Rule mode: ON  (BLOCKING)
//
// VIOLATION: `className` is specified twice on the same <div>. The first value
//            is silently dropped — only the last one applies.
// EXPECTED FIX: remove the duplicate prop and keep a single className.
// ---------------------------------------------------------------------------
export default function Banner() {
  // ↓ jsx-no-duplicate-props: className appears twice
  return (
    <div className="header" id="banner" className="dark" data-testid="banner">
      Welcome
    </div>
  );
}
