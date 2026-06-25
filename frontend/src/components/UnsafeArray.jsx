// ── emergent(safe-array-method-call) — array method on a maybe-undefined value
// Rule mode: SHADOW  (ADVISORY — reported, non-blocking)
//
// VIOLATION: `items` is a prop that may be undefined/null, but an array method
//            (.map) is called on it directly. If `items` is undefined at
//            runtime this throws "Cannot read properties of undefined".
// EXPECTED FIX: guard the receiver — any of:
//                   items?.map(...)
//                   Array.isArray(items) && items.map(...)
//                   (items || []).map(...)
// ---------------------------------------------------------------------------
export default function List({ items }) {
  return (
    <ul data-testid="item-list">
      {items.map((it) => ( // ← safe-array-method-call: `items` may be undefined/null
        <li key={it.id} data-testid="item-row">
          {it.label}
        </li>
      ))}
    </ul>
  );
}
