import { useState } from "react";

const PLACEHOLDER = `A->B
A->C
B->D
C->E
C->F`;

/**
 * Edge input textarea with submit button and loading state.
 */
export default function InputPanel({ onSubmit, loading }) {
  const [text, setText] = useState("");

  function handleSubmit(e) {
    e.preventDefault();
    const lines = text
      .split("\n")
      .map((l) => l.trim())
      .filter(Boolean);
    if (lines.length === 0) return;
    onSubmit(lines);
  }

  function handleClear() {
    setText("");
  }

  function handleLoadSample() {
    setText(PLACEHOLDER);
  }

  return (
    <form onSubmit={handleSubmit} className="glass-card p-6 md:p-8 slide-up" id="input-panel">
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-xl font-semibold text-surface-100">
          📝 Edge Input
        </h2>
        <div className="flex gap-2">
          <button
            type="button"
            onClick={handleLoadSample}
            className="text-xs px-3 py-1.5 rounded-lg bg-primary-500/10 border border-primary-500/20 text-primary-300 hover:bg-primary-500/20 transition-colors cursor-pointer"
          >
            Load Sample
          </button>
          <button
            type="button"
            onClick={handleClear}
            className="text-xs px-3 py-1.5 rounded-lg bg-surface-700/50 border border-surface-600/30 text-surface-400 hover:text-surface-200 transition-colors cursor-pointer"
          >
            Clear
          </button>
        </div>
      </div>

      <p className="text-surface-400 text-sm mb-4">
        Enter one edge per line in <code className="text-primary-300 bg-primary-500/10 px-1.5 py-0.5 rounded text-xs">X-&gt;Y</code> format (uppercase A-Z)
      </p>

      <textarea
        id="edge-input"
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder={PLACEHOLDER}
        rows={8}
        className="w-full bg-surface-900/60 border border-surface-700 rounded-xl px-4 py-3 text-surface-100 placeholder-surface-600 font-mono text-sm leading-relaxed focus:outline-none focus:ring-2 focus:ring-primary-500/40 focus:border-primary-500/40 resize-y transition-all"
      />

      <button
        id="submit-btn"
        type="submit"
        disabled={loading || !text.trim()}
        className="mt-4 w-full py-3 rounded-xl font-semibold text-white bg-gradient-to-r from-primary-600 to-primary-500 hover:from-primary-500 hover:to-primary-400 disabled:opacity-40 disabled:cursor-not-allowed transition-all duration-300 cursor-pointer flex items-center justify-center gap-2"
      >
        {loading ? (
          <>
            <span className="w-5 h-5 border-2 border-white/30 border-t-white rounded-full inline-block" style={{ animation: "spin 0.8s linear infinite" }} />
            Processing…
          </>
        ) : (
          "Process Hierarchy"
        )}
      </button>
    </form>
  );
}
