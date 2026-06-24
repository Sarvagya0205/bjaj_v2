/**
 * Card showing duplicate edges returned by the API.
 */
export default function DuplicateEdges({ edges }) {
  if (!edges || edges.length === 0) return null;

  return (
    <div className="glass-card p-6 md:p-8 slide-up" id="duplicate-edges">
      <h2 className="text-xl font-semibold text-surface-100 mb-4">
        🔁 Duplicate Edges
        <span className="ml-2 text-sm font-normal text-warning">({edges.length})</span>
      </h2>

      <div className="flex flex-wrap gap-2">
        {edges.map((edge, i) => (
          <span
            key={i}
            className="inline-flex items-center px-3 py-1.5 rounded-lg bg-warning/10 border border-warning/20 text-warning text-sm font-mono"
          >
            {edge}
          </span>
        ))}
      </div>
    </div>
  );
}
