import {
  BrowserRouter,
  Routes,
  Route,
} from "react-router-dom";

import Sidebar from "./components/Sidebar";

import Dashboard from "./pages/Dashboard";
import Employees from "./pages/Employees";
import Resources from "./pages/Resources";
import Requests from "./pages/Requests";
import Grants from "./pages/Grants";
import Reviews from "./pages/Reviews";
import AuditLogs from "./pages/AuditLogs";
import RiskProfiles from "./pages/RiskProfiles";
import SecurityIncidents from "./pages/SecurityIncidents";
import SecurityAssessment from "./pages/SecurityAssessment";
import AskAegisAI from "./pages/AskAegisAI";
import IncidentSimulator from "./pages/IncidentSimulator";
import AnalystReport from "./pages/AnalystReport";
import PolicyIntelligence from "./pages/PolicyIntelligence";
import GovernanceAgent from "./pages/GovernanceAgent";
import AIAnalystReport from "./pages/AIAnalystReport";
import Login from "./pages/Login";


function App() {
  return (
    <BrowserRouter>
      <div
        style={{
          display: "flex",
          background: "#f8fafc",
        }}
      >
        <Sidebar />
        <div
          style={{
            background: "white",
            padding: "20px",
            boxShadow:
              "0 2px 10px rgba(0,0,0,0.08)",
            marginBottom: "20px",
            borderRadius: "12px",
          }}
        >
          <h2>
            AegisAI Governance Portal
          </h2>

          <p>
            Identity Governance • Insider Risk
            • AI Security Copilot
          </p>
        </div>
        <div
          style={{
            flex: 1,
            padding: "30px",
          }}
        >
          <Routes>
            <Route
              path="/"
              element={<Dashboard />}
            />

            <Route
              path="/employees"
              element={<Employees />}
            />

            <Route
              path="/resources"
              element={<Resources />}
            />

            <Route
              path="/requests"
              element={<Requests />}
            />

            <Route
              path="/grants"
              element={<Grants />}
            />

            <Route
              path="/reviews"
              element={<Reviews />}
            />

            <Route
              path="/audit-logs"
              element={<AuditLogs />}
            />

            <Route
              path="/risk-profiles"
              element={<RiskProfiles />}
            />

            <Route
              path="/security-incidents"
              element={<SecurityIncidents />}
            />

            <Route
              path="/security-assessment"
              element={<SecurityAssessment />}
            />

            <Route
              path="/analyst-report"
              element={<AnalystReport />}
            />

            <Route
              path="/ask-aegisai"
              element={<AskAegisAI />}
            />

            <Route
              path="/incident-simulator"
              element={<IncidentSimulator />}
            />

            <Route
              path="/policy-intelligence"
              element={<PolicyIntelligence />}
            />

            <Route
              path="/governance-agent"
              element={
                <GovernanceAgent />
              }
            />

            <Route
              path="/ai-analyst-report"
              element={<AIAnalystReport />}
            />

            <Route
              path="/login"
              element={<Login />}
            />



          </Routes>
        </div>
      </div>
    </BrowserRouter>
  );
}

export default App;