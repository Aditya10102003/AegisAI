import { Link } from "react-router-dom";

export default function Sidebar() {
  const itemStyle = {
    color: "white",
    textDecoration: "none",
    padding: "10px",
    borderRadius: "8px",
  };

  return (
    <div
      style={{
        width: "260px",
        background: "#082f49",
        color: "white",
        minHeight: "100vh",
        padding: "25px",
      }}
    >
      <h2>🏦 AegisAI</h2>

      <p
        style={{
          marginBottom: "30px",
          opacity: 0.8,
          fontSize: "12px",
        }}
      >
        Governance & Insider Risk
      </p>

      <div
        style={{
          display: "flex",
          flexDirection: "column",
          gap: "8px",
        }}
      >
        <Link to="/" style={itemStyle}>
          📊 Dashboard
        </Link>

        <Link
          to="/employees"
          style={itemStyle}
        >
          👥 Employees
        </Link>

        <Link
          to="/resources"
          style={itemStyle}
        >
          🔐 Resources
        </Link>

        <Link
          to="/requests"
          style={itemStyle}
        >
          📋 Requests
        </Link>

        <Link
          to="/grants"
          style={itemStyle}
        >
          ✅ Grants
        </Link>

        <Link
          to="/reviews"
          style={itemStyle}
        >
          🔍 Reviews
        </Link>

        <Link
          to="/audit-logs"
          style={itemStyle}
        >
          📑 Audit Logs
        </Link>

        <Link
          to="/security-incidents"
          style={itemStyle}
        >
          🚨 Security Incidents
        </Link>

        <Link
          to="/incident-simulator"
          style={itemStyle}
        >
          ⚡ Incident Simulator
        </Link>

        <Link
          to="/risk-profiles"
          style={itemStyle}
        >
          ⚠️ Risk Profiles
        </Link>

        <Link
          to="/security-assessment"
          style={itemStyle}
        >
          🛡️ Assessment
        </Link>

        <Link
          to="/analyst-report"
          style={itemStyle}
        >
          📄 Analyst Report
        </Link>

        <Link
          to="/policy-intelligence"
          style={itemStyle}
        >
          🔎 Policy Intelligence
        </Link>

        <Link
          to="/governance-agent"
          style={itemStyle}
        >
          🧠 Governance Agent
        </Link>

        <Link
          to="/ai-analyst-report"
          style={itemStyle}
        >
          🤖 AI Analyst Report
        </Link>

        <Link
          to="/ask-aegisai"
          style={itemStyle}
        >
          🤖 Ask AegisAI
        </Link>




      </div>
    </div>
  );
}