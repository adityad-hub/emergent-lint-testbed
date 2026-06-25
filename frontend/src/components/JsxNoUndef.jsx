// ── emergent-react(jsx-no-undef) — JSX uses an undefined component ──────────
// Rule mode: ON  (BLOCKING)
//
// VIOLATION: <UserCard> is rendered but never imported or defined.
// EXPECTED FIX: import the component, e.g.
//                   import UserCard from "./UserCard";
// (data-testid added so this file isolates ONLY the jsx-no-undef rule.)
// ---------------------------------------------------------------------------
export default function Profile() {
  return <UserCard data-testid="profile-card" />; // ← jsx-no-undef: UserCard undefined
}
