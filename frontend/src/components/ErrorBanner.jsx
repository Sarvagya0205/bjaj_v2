/**
 * Error banner for API/network errors.
 */
export default function ErrorBanner({ message, onDismiss }) {
  if (!message) return null;

  return (
    <div
      className="glass-card p-5 border-danger/30 bg-danger/5 fade-in flex items-start gap-3"
      id="error-banner"
      role="alert"
    >
      <span className="text-danger text-xl flex-shrink-0">✕</span>
      <div className="flex-1">
        <h3 className="text-danger font-semibold mb-1">Something went wrong</h3>
        <p className="text-surface-300 text-sm">{message}</p>
      </div>
      {onDismiss && (
        <button
          onClick={onDismiss}
          className="text-surface-400 hover:text-surface-200 transition-colors cursor-pointer"
          aria-label="Dismiss error"
        >
          ✕
        </button>
      )}
    </div>
  );
}
