import { useEffect, useState } from "react";
import axios from "axios";
import EmployeeSelector
from "../components/EmployeeSelector";
export default function AnalystReport() {

  const [report, setReport] =
    useState(null);

    const [
      selectedEmployee,
      setSelectedEmployee
    ] = useState(
      "EMP001"
    );

    useEffect(() => {
        axios
          .get(
            "http://127.0.0.1:8000/api/analyst-report1",
            {
              params: {
                employee_id:
                  selectedEmployee,
              },
            }
          )
          .then((res) => {
            console.log(res.data);
            setReport(res.data);
          })
          .catch((err) => {
            console.error(err);
          });
        }, [selectedEmployee]);

  if (!report) {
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
      <h1>
        📄 Analyst Report
      </h1>

      <div className="card">

        <h2>
          {report.employee}
        </h2>

      </div>

      <div
        className="card"
        style={{
          marginTop: "20px",
          whiteSpace: "pre-wrap",
          lineHeight: "1.8",
        }}
      >
        {report.report}
      </div>

    </div>
  );
}