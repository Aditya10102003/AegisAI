import { useEffect, useState } from "react";
import axios from "axios";
import EmployeeSelector
from "../components/EmployeeSelector";
export default function SecurityAssessment() {
  const [data, setData] = useState(null);
  const [
    selectedEmployee,
    setSelectedEmployee
  ] = useState(
    "EMP001"
  );

  useEffect(() => {
  
  

  axios.get(
    "http://127.0.0.1:8000/api/security-assessment-v2",
    {
      params: {
        employee_id: selectedEmployee
      },
    
    }
  )
      .then(
        (res) =>
          setData(res.data)
      );
  
  }, [selectedEmployee]);

  if (!data) {
    return <h2>Loading...</h2>;
  }

  return (
    <div>

      <EmployeeSelector
        selectedEmployee={
          selectedEmployee
        }
        setSelectedEmployee={
          setSelectedEmployee
        }
      />
      <h1>🛡 Security Assessment</h1>

      <div className="card">

        <h2>
          {data.employee}
          {" "}
          ({data.employee_number})
        </h2>

        <p>
          Risk Score:
          {" "}
          <strong>
            {data.risk_score}
          </strong>
        </p>

        <p>
          Risk Level:
          {" "}
          <strong>
            {data.risk_level}
          </strong>
        </p>

      </div>

      <div
        className="card"
        style={{
          marginTop: "20px"
        }}
      >
        <h3>Access Groups</h3>

        <ul>
          {data.groups.map(
            (g) => (
              <li key={g}>
                {g}
              </li>
            )
          )}
        </ul>
      </div>

      <div
        className="card"
        style={{
          marginTop: "20px"
        }}
      >
        <h3>Resources</h3>

        <ul>
          {data.resources.map(
            (r) => (
              <li key={r}>
                {r}
              </li>
            )
          )}
        </ul>
      </div>

      <div
        className="card"
        style={{
          marginTop: "20px"
        }}
      >
        <h3>Security Incidents</h3>

        <ul>
          {data.incidents.map(
            (i, index) => (
              <li key={index}>
                {i}
              </li>
            )
          )}
        </ul>
      </div>

      <div
        className="card"
        style={{
          marginTop: "20px"
        }}
      >
        <h3>Access Revocations</h3>

        <ul>
          {data.revocations.map(
            (r, index) => (
              <li key={index}>
                {r.group}
                {" - "}
                {r.reason}
              </li>
            )
          )}
        </ul>
      </div>
    </div>
  );
}