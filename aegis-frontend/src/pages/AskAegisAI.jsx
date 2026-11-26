import { useState } from "react";
import axios from "axios";

export default function AskAegisAI() {
  const [employeeId, setEmployeeId] = useState("EMP001");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);
  const suggestedQuestions = [
    "Why is EMP001 considered high risk?",
    "Which policies did EMP001 violate?",
    "Should EMP001 receive access to customer documents?",
    "Summarize EMP001's security posture.",
    "What actions should management take?",
  ];

  const askCopilot = async () => {
    if (!question.trim()) return;

    setLoading(true);

    try {
      const response = await axios.post(
        `http://127.0.0.1:8000/api/security-copilot`,
        null,
        {
          params: {
            employee_id: employeeId,
            question: question,
          },
        }
      );

      setAnswer(response.data.answer);
    } catch (error) {
      console.error(error);
      setAnswer("Unable to generate response.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h1>Ask AegisAI</h1>

      <div
        style={{
          display: "flex",
          flexDirection: "column",
          gap: "12px",
          maxWidth: "800px",
        }}
      >
        <input
          type="text"
          placeholder="Employee ID"
          value={employeeId}
          onChange={(e) =>
            setEmployeeId(e.target.value)
          }
          style={{
            padding: "10px",
          }}
        />

        <div
        style={{
            display: "flex",
            flexWrap: "wrap",
            gap: "10px",
        }}
        >
        {suggestedQuestions.map((q) => (
            <button
            key={q}
            onClick={() => setQuestion(q)}
            style={{
                padding: "8px 12px",
                borderRadius: "20px",
                border: "1px solid #cbd5e1",
                background: "#f8fafc",
                cursor: "pointer",
            }}
            >
            {q}
            </button>
        ))}
        </div>

        <textarea
          rows="5"
          value={question}
          placeholder="Ask a question..."
          onChange={(e) =>
            setQuestion(e.target.value)
          }
          style={{
            padding: "10px",
          }}
        />

        <button
            onClick={askCopilot}
            disabled={loading}
            style={{
                padding: "12px",
                backgroundColor: "#2563eb",
                color: "white",
                border: "none",
                borderRadius: "6px",
                cursor: "pointer",
            }}
            >
            {loading
                ? "Analyzing Risk..."
                : "Ask Security Copilot"}
        </button>
      </div>

      {loading && (
        <div
          style={{
            marginTop: "20px",
          }}
        >
          Generating response...
        </div>
      )}

      {answer && !loading && (
        <div
          style={{
            marginTop: "30px",
            padding: "20px",
            background: "#f8fafc",
            borderRadius: "10px",
            whiteSpace: "pre-wrap",
            lineHeight: "1.6",
          }}
        >
          <h3>Security Copilot Response</h3>
          {answer}
        </div>
      )}
    </div>
  );
}