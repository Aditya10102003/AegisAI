import { useEffect, useState } from "react";
import axios from "axios";

export default function Employees() {
  const [employees, setEmployees] = useState([]);

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/employees")
      .then((response) => {
        setEmployees(response.data);
      })
      .catch((error) => {
        console.error(error);
      });
  }, []);

  return (
    <div>
      <h1>👥 Employees</h1>

      <table
        style={{
          width: "100%",
          borderCollapse: "collapse",
          marginTop: "20px",
        }}
      >
        <thead>
          <tr>
            <th>Employee</th>
            <th>Department</th>
            <th>Role</th>
            <th>Email</th>
          </tr>
        </thead>

        <tbody>
          {employees.map((employee) => (
            <tr key={employee.employee_id}>
              <td>
                <strong>{employee.full_name}</strong>
                <br />
                <span
                  style={{
                    color: "#64748b",
                    fontSize: "14px",
                  }}
                >
                  ({employee.employee_number})
                </span>
              </td>

              <td>{employee.department}</td>

              <td>
                <span
                  style={{
                    padding: "6px 12px",
                    borderRadius: "999px",
                    backgroundColor: "#dbeafe",
                    color: "#1d4ed8",
                    fontSize: "14px",
                  }}
                >
                  {employee.role}
                </span>
              </td>

              <td>{employee.email}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}