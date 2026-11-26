import { useEffect, useState } from "react";
import axios from "axios";

export default function SecurityIncidents() {
  const [incidents, setIncidents] = useState([]);

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/security-incidents")
      .then((response) => {
        setIncidents(response.data);
      })
      .catch((error) => {
        console.error(error);
      });
  }, []);

  return (
    <div>
      <h1>Security Incidents</h1>

      <table
        style={{
          width: "100%",
          borderCollapse: "collapse",
          marginTop: "20px",
        }}
      >
        <thead>
          <tr>
            <th>Incident Type</th>
            <th>Severity</th>
            <th>Description</th>
            <th>Timestamp</th>
          </tr>
        </thead>

        <tbody>
          {incidents.map((incident) => (
            <tr key={incident.id}>
              <td>{incident.incident_type}</td>

              <td>
                <span
                  style={{
                    padding: "6px 12px",
                    borderRadius: "6px",
                    backgroundColor:
                      incident.severity === "HIGH"
                        ? "#fee2e2"
                        : incident.severity === "MEDIUM"
                        ? "#fef3c7"
                        : "#d1fae5",
                  }}
                >
                  {incident.severity}
                </span>
              </td>

              <td>{incident.description}</td>

              <td>
                {new Date(
                  incident.timestamp
                ).toLocaleString()}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}