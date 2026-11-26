import { useEffect, useState } from "react";
import axios from "axios";

import EmployeeSelector
from "../components/EmployeeSelector";

export default function AIAnalystReport() {

  const [report, setReport] =
    useState(null);

  const [loading, setLoading] =
    useState(false);

  const [
    selectedEmployee,
    setSelectedEmployee
  ] = useState(
    "EMP001"
  );

  useEffect(() => {

    setLoading(true);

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

        setReport(
          res.data
        );

      })
      .catch((err) => {

        console.error(err);

      })
      .finally(() => {

        setLoading(false);

      });

  }, [selectedEmployee]);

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
        🤖 AI Analyst Report
      </h1>

      {loading && (

        <div className="card">
          <h3>
            Generating report...
          </h3>
        </div>

      )}

      {!loading && report && (

        <>

          <div className="card">

            <h2>
              {report.employee}
            </h2>

          </div>

          <div
            className="card"
            style={{
              marginTop: "20px",
              whiteSpace:
                "pre-wrap",
              lineHeight: "1.8",
            }}
          >

            {report.report}

          </div>

        </>

      )}

    </div>
  );
}