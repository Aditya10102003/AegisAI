import { useEffect, useState } from "react";
import axios from "axios";

export default function IncidentSimulator() {
  const [employees, setEmployees] = useState([]);
  const [employeeId, setEmployeeId] = useState("");
  const [incidentType, setIncidentType] =
    useState("UNAUTHORIZED_USB");
  const [severity, setSeverity] =
    useState("HIGH");
  const [description, setDescription] =
    useState("");
  const [message, setMessage] =
    useState("");

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/employees")
      .then((response) => {
        setEmployees(response.data);

        if (response.data.length > 0) {
          setEmployeeId(
            response.data[0].employee_id
          );
        }
      });
  }, []);

  const generateIncident = async () => {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/api/security-incidents",
        null,
        {
          params: {
            employee_id: employeeId,
            incident_type: incidentType,
            severity,
            description,
          },
        }
      );

      setMessage(
        `Incident Created: ${response.data.incident_type}`
      );

      setDescription("");
    } catch (error) {
      console.error(error);
      setMessage(
        "Failed to create incident."
      );
    }
  };

  return (
    <div>
      <h1>⚡ Incident Simulator</h1>

      <div className="card">

        <div style={{ marginBottom: "15px" }}>
          <label>Employee</label>

          <select
            value={employeeId}
            onChange={(e) =>
              setEmployeeId(e.target.value)
            }
          >
            {employees.map((employee) => (
              <option
                key={employee.employee_id}
                value={employee.employee_id}
              >
                {employee.full_name}
                {" "}
                ({employee.employee_number})
              </option>
            ))}
          </select>
        </div>

        <div style={{ marginBottom: "15px" }}>
          <label>Incident Type</label>

          <select
            value={incidentType}
            onChange={(e) =>
              setIncidentType(
                e.target.value
              )
            }
          >
            <option>
              UNAUTHORIZED_USB
            </option>

            <option>
              EMAIL_FORWARD
            </option>

            <option>
              GOOGLE_DRIVE_SHARE
            </option>

            <option>
              PROXY_VIOLATION
            </option>
          </select>
        </div>

        <div style={{ marginBottom: "15px" }}>
          <label>Severity</label>

          <select
            value={severity}
            onChange={(e) =>
              setSeverity(
                e.target.value
              )
            }
          >
            <option>LOW</option>
            <option>MEDIUM</option>
            <option>HIGH</option>
            <option>CRITICAL</option>
          </select>
        </div>

        <div style={{ marginBottom: "15px" }}>
          <label>Description</label>

          <textarea
            rows="4"
            value={description}
            onChange={(e) =>
              setDescription(
                e.target.value
              )
            }
          />
        </div>

        <button
          onClick={generateIncident}
        >
          Generate Incident
        </button>

        {message && (
          <p
            style={{
              marginTop: "15px",
            }}
          >
            {message}
          </p>
        )}
      </div>
    </div>
  );
}