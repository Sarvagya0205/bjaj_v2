/**
 * Hero section with animated gradient title and description.
 */
export default function Hero() {
  return (
    <section className="relative text-center py-16 md:py-24 px-4 fade-in overflow-hidden">
      {/* Background glow orbs */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] rounded-full bg-primary-500/5 blur-3xl pointer-events-none" />
      <div className="absolute top-1/4 right-1/4 w-[300px] h-[300px] rounded-full bg-cyan-400/5 blur-3xl pointer-events-none" />

      <div className="relative z-10 max-w-3xl mx-auto">
        <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-primary-500/10 border border-primary-500/20 text-primary-300 text-sm font-medium mb-6">
          <span className="w-2 h-2 rounded-full bg-success pulse-dot" />
          Chitkara Full Stack Challenge
        </div>

        <h1 className="text-4xl sm:text-5xl md:text-6xl font-extrabold tracking-tight mb-4">
          <span className="gradient-text">Hierarchy</span>{" "}
          <span className="text-surface-100">Processor</span>
        </h1>

        <p className="text-surface-400 text-lg md:text-xl max-w-2xl mx-auto leading-relaxed">
          Parse directed edges, detect cycles, build tree hierarchies, and
          visualise the results — all in real time.
        </p>
      </div>
    </section>
  );
}
