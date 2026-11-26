import {
    useEffect,
    useState
  } from "react";
  
  import axios from "axios";
  
  export default function EmployeeSelector({
    selectedEmployee,
    setSelectedEmployee,
  }) {
  
    const [employees, setEmployees] =
      useState([]);
  
    useEffect(() => {
  
      axios
        .get(
          "http://127.0.0.1:8000/api/employees-list"
        )
        .then((res) => {
  
          setEmployees(
            res.data
          );
  
        });
  
    }, []);

    return (

        <select
          value={selectedEmployee}
          onChange={(e) =>
            setSelectedEmployee(
              e.target.value
            )
          }
        >
    
          {employees.map(
            (employee) => (
    
              <option
                key={
                  employee.employee_id
                }
                value={
                  employee.employee_id
                }
              >
    
                {employee.name}
                {" ("}
                {employee.employee_number}
                {")"}
    
              </option>
    
            )
          )}
    
        </select>
    
      );
    }