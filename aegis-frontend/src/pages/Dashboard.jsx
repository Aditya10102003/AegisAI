import { useEffect, useState } from "react";
import axios from "axios";

function Card({ title, value, icon }) {
  return (
    <div className="card">
      <div
        style={{
          fontSize: "32px",
          marginBottom: "10px",
        }}
      >
        {icon}
      </div>

      <h3
        style={{
          color: "#64748b",
          marginBottom: "10px",
        }}
      >
        {title}
      </h3>

      <h1
        style={{
          color: "#0f4c81",
        }}
      >
        {value}
      </h1>
    </div>
  );
}

export default function Dashboard() {
  const [dashboard, setDashboard] = useState(null);

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/dashboard")
      .then((res) => setDashboard(res.data));
  }, []);

  if (!dashboard) {
    return <h2>Loading Dashboard...</h2>;
  }

  return (
    <>
      <h1>🏦 Governance Dashboard</h1>

      <p
        style={{
          marginBottom: "25px",
          color: "#64748b",
        }}
      >
        Identity Governance • Insider Risk • AI Security Copilot
      </p>

      <div
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(auto-fit, minmax(220px, 1fr))",
          gap: "20px",
        }}
      >
        <Card
          title="Employees"
          value={dashboard.employees}
          icon="👥"
        />

        <Card
          title="Resources"
          value={dashboard.resources}
          icon="🔐"
        />

        <Card
          title="Pending Requests"
          value={dashboard.pending_requests}
          icon="📋"
        />

        <Card
          title="Active Grants"
          value={dashboard.active_grants}
          icon="✅"
        />

        <Card
          title="Reviews Due"
          value={dashboard.pending_reviews}
          icon="⚠️"
        />


        <Card
          title="Security Incidents"
          value={dashboard.security_incidents}
          icon="🚨"
        />

        <Card
          title="High Risk Users"
          value={dashboard.high_risk_users}
          icon="🔴"
        />

        <Card
          title="AI Assessments"
          value={dashboard.ai_assessments}
          icon="🤖"
        />        
      </div>


      <div
        className="card"
        style={{
          marginTop: "30px",
        }}
      >
        <h2>Executive Summary</h2>

        <p
          style={{
            marginTop: "15px",
            lineHeight: "1.8",
          }}
        >
          AegisAI provides identity governance,
          access management, insider-risk
          monitoring, policy-aware security
          assessments, and AI-powered risk
          recommendations across the banking
          environment.
        </p>
      </div>
    </>
  );
}