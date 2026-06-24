/**
 * Summary card showing total trees, cycles, and largest tree root.
 */
export default function SummaryCard({ summary, userInfo }) {
  if (!summary) return null;

  const stats = [
    {
      label: "Trees",
      value: summary.total_trees,
      color: "text-success",
      bg: "bg-success/10",
      border: "border-success/20",
      icon: "🌳",
    },
    {
      label: "Cycles",
      value: summary.total_cycles,
      color: "text-warning",
      bg: "bg-warning/10",
      border: "border-warning/20",
      icon: "🔄",
    },
    {
      label: "Largest Root",
      value: summary.largest_tree_root || "—",
      color: "text-primary-400",
      bg: "bg-primary-500/10",
      border: "border-primary-500/20",
      icon: "👑",
    },
  ];

  return (
    <div className="glass-card p-6 md:p-8 slide-up" id="summary-card">
      <h2 className="text-xl font-semibold text-surface-100 mb-2">📊 Summary</h2>

      {/* User info bar */}
      {userInfo && (
        <div className="flex flex-wrap gap-3 mb-6 text-xs text-surface-400">
          <span className="px-2.5 py-1 rounded-lg bg-surface-800 border border-surface-700">
            {userInfo.user_id}
          </span>
          <span className="px-2.5 py-1 rounded-lg bg-surface-800 border border-surface-700">
            {userInfo.email_id}
          </span>
          <span className="px-2.5 py-1 rounded-lg bg-surface-800 border border-surface-700">
            {userInfo.college_roll_number}
          </span>
        </div>
      )}

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        {stats.map((s) => (
          <div
            key={s.label}
            className={`flex items-center gap-3 p-4 rounded-xl ${s.bg} border ${s.border}`}
          >
            <span className="text-2xl">{s.icon}</span>
            <div>
              <div className={`text-2xl font-bold ${s.color}`}>{s.value}</div>
              <div className="text-surface-400 text-sm">{s.label}</div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
