/**
 * Card showing invalid entries returned by the API.
 */
export default function InvalidEntries({ entries }) {
  if (!entries || entries.length === 0) return null;

  return (
    <div className="glass-card p-6 md:p-8 slide-up" id="invalid-entries">
      <h2 className="text-xl font-semibold text-surface-100 mb-4">
        ⚠️ Invalid Entries
        <span className="ml-2 text-sm font-normal text-danger">({entries.length})</span>
      </h2>

      <div className="flex flex-wrap gap-2">
        {entries.map((entry, i) => (
          <span
            key={i}
            className="inline-flex items-center px-3 py-1.5 rounded-lg bg-danger/10 border border-danger/20 text-danger text-sm font-mono"
          >
            {entry || <em className="text-danger/60">empty</em>}
          </span>
        ))}
      </div>
    </div>
  );
}
