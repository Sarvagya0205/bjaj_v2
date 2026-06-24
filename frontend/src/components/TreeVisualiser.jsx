/**
 * Recursive tree visualiser.
 * Renders a nested tree as an indented, styled ASCII-like tree.
 */

function TreeNode({ name, children, isLast, prefix }) {
  const connector = isLast ? "└── " : "├── ";
  const childPrefix = prefix + (isLast ? "    " : "│   ");
  const childKeys = Object.keys(children).sort();

  return (
    <div className="font-mono text-sm leading-6">
      <div className="flex items-center">
        <span className="text-surface-500 whitespace-pre select-none">{prefix}{connector}</span>
        <span className="text-primary-300 font-semibold">{name}</span>
        {childKeys.length === 0 && (
          <span className="ml-2 text-surface-600 text-xs italic">leaf</span>
        )}
      </div>
      {childKeys.map((key, i) => (
        <TreeNode
          key={key}
          name={key}
          children={children[key]}
          isLast={i === childKeys.length - 1}
          prefix={childPrefix}
        />
      ))}
    </div>
  );
}

function RootTree({ name, subtree }) {
  const childKeys = Object.keys(subtree).sort();

  return (
    <div className="font-mono text-sm leading-6">
      <div className="flex items-center mb-1">
        <span className="text-cyan-400 font-bold text-base">{name}</span>
        <span className="ml-2 text-surface-500 text-xs">(root)</span>
      </div>
      {childKeys.map((key, i) => (
        <TreeNode
          key={key}
          name={key}
          children={subtree[key]}
          isLast={i === childKeys.length - 1}
          prefix=""
        />
      ))}
    </div>
  );
}

export default function TreeVisualiser({ hierarchies }) {
  if (!hierarchies || hierarchies.length === 0) return null;

  return (
    <div className="glass-card p-6 md:p-8 slide-up" id="tree-visualiser">
      <h2 className="text-xl font-semibold text-surface-100 mb-6">🌲 Hierarchies</h2>

      <div className="grid gap-4">
        {hierarchies.map((h, idx) => (
          <div
            key={idx}
            className={`p-5 rounded-xl border ${
              h.has_cycle
                ? "bg-warning/5 border-warning/20"
                : "bg-surface-900/40 border-surface-700/50"
            }`}
          >
            {/* Header badges */}
            <div className="flex flex-wrap items-center gap-2 mb-3">
              {h.has_cycle ? (
                <span className="px-2.5 py-1 rounded-lg bg-warning/15 text-warning text-xs font-medium border border-warning/20">
                  🔄 Cyclic Component
                </span>
              ) : (
                <span className="px-2.5 py-1 rounded-lg bg-success/15 text-success text-xs font-medium border border-success/20">
                  🌳 Tree
                </span>
              )}
              <span className="px-2.5 py-1 rounded-lg bg-surface-800 text-surface-300 text-xs border border-surface-700">
                Root: <strong>{h.root}</strong>
              </span>
              {h.depth != null && (
                <span className="px-2.5 py-1 rounded-lg bg-primary-500/10 text-primary-300 text-xs border border-primary-500/20">
                  Depth: {h.depth}
                </span>
              )}
            </div>

            {/* Tree body */}
            {h.has_cycle ? (
              <p className="text-surface-400 text-sm italic">
                This component contains a cycle — tree structure cannot be rendered.
              </p>
            ) : (
              <div className="overflow-x-auto">
                {Object.entries(h.tree).map(([rootName, subtree]) => (
                  <RootTree key={rootName} name={rootName} subtree={subtree} />
                ))}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
