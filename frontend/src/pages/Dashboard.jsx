import { useState, useRef } from "react";
import { postBFHL } from "../services/api";
import Hero from "../components/Hero";
import InputPanel from "../components/InputPanel";
import SummaryCard from "../components/SummaryCard";
import TreeVisualiser from "../components/TreeVisualiser";
import InvalidEntries from "../components/InvalidEntries";
import DuplicateEdges from "../components/DuplicateEdges";
import ErrorBanner from "../components/ErrorBanner";

/**
 * Main dashboard page that orchestrates the BFHL workflow.
 */
export default function Dashboard() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const resultRef = useRef(null);

  async function handleSubmit(lines) {
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const data = await postBFHL(lines);
      setResult(data);
      // Scroll to results after short delay for animation
      setTimeout(() => {
        resultRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
      }, 150);
    } catch (err) {
      const msg =
        err.response?.data?.detail ||
        err.message ||
        "Failed to process hierarchy. Is the backend running?";
      setError(msg);
    } finally {
      setLoading(false);
    }
  }

  const userInfo = result
    ? {
        user_id: result.user_id,
        email_id: result.email_id,
        college_roll_number: result.college_roll_number,
      }
    : null;

  return (
    <div className="min-h-screen">
      <Hero />

      <main className="max-w-4xl mx-auto px-4 pb-24 space-y-6">
        <InputPanel onSubmit={handleSubmit} loading={loading} />

        <ErrorBanner message={error} onDismiss={() => setError(null)} />

        {/* Results section */}
        <div ref={resultRef} className="space-y-6">
          {result && (
            <>
              <SummaryCard summary={result.summary} userInfo={userInfo} />
              <TreeVisualiser hierarchies={result.hierarchies} />
              <InvalidEntries entries={result.invalid_entries} />
              <DuplicateEdges edges={result.duplicate_edges} />
            </>
          )}
        </div>
      </main>

      {/* Footer */}
      <footer className="text-center py-8 text-surface-600 text-sm border-t border-surface-800/50">
        <p>BFHL Hierarchy Processor • Chitkara Full Stack Challenge</p>
      </footer>
    </div>
  );
}
