import { useEffect, useState } from "react";
import axios from "axios";

export default function RiskProfiles() {
  const [profiles, setProfiles] = useState([]);

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/risk-profiles")
      .then((response) => {
        setProfiles(response.data);
      })
      .catch((error) => {
        console.error(error);
      });
  }, []);

  const getColor = (level) => {
    if (level === "HIGH") return "#fee2e2";
    if (level === "MEDIUM") return "#fef3c7";
    return "#d1fae5";
  };

  const getTextColor = (level) => {
    if (level === "HIGH") return "red";
    if (level === "MEDIUM") return "#92400e";
    return "green";
  };

  return (
    <div>
      <h1>Risk Profiles</h1>

      <table
        style={{
          width: "100%",
          borderCollapse: "collapse",
          marginTop: "20px",
        }}
      >
        <thead>
          <tr>
            <th>Employee ID</th>
            <th>Risk Score</th>
            <th>Risk Level</th>
            <th>Incident Count</th>
          </tr>
        </thead>

        <tbody>
          {profiles.map((profile, index) => (
            <tr key={index}>
              <td>{profile.employee_id}</td>

              <td>{profile.risk_score}</td>

              <td>
                <span
                  style={{
                    padding: "6px 12px",
                    borderRadius: "6px",
                    backgroundColor: getColor(
                      profile.risk_level
                    ),
                    color: getTextColor(
                      profile.risk_level
                    ),
                  }}
                >
                  {profile.risk_level}
                </span>
              </td>

              <td>{profile.incident_count}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}