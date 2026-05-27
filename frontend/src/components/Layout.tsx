import { Link, NavLink, Outlet } from "react-router-dom";

const navigation = [
  { to: "/", label: "Dashboard" },
  { to: "/upload", label: "Upload Resume" },
  { to: "/job-description", label: "Job Description" },
  { to: "/talent-intelligence", label: "Talent Intelligence" },
  { to: "/history", label: "Previous Scans" },
];

export function Layout() {
  return (
    <div className="min-h-screen">
      <header className="border-b border-ink/10 bg-white/70 backdrop-blur">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">
          <Link to="/" className="max-w-xl">
            <p className="font-display text-xl font-extrabold tracking-tight text-ink">
              AI-Powered Talent Intelligence & Resume Screening Platform
            </p>
            <p className="text-sm text-ink/60">
              Resume screening, candidate ranking, agentic skill-gap detection, hybrid RAG, and AI observability in one workflow.
            </p>
          </Link>
          <nav className="hidden gap-3 md:flex">
            {navigation.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                className={({ isActive }) =>
                  `rounded-full px-4 py-2 text-sm font-semibold transition ${
                    isActive ? "bg-accent text-white" : "bg-ink/5 text-ink hover:bg-ink/10"
                  }`
                }
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-7xl px-6 py-8">
        <Outlet />
      </main>
    </div>
  );
}
