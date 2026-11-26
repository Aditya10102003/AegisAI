import { useState } from "react";
import axios from "axios";

export default function PolicyIntelligence() {

  const [question, setQuestion] =
    useState("");

  const [answer, setAnswer] =
    useState("");

  const [loading, setLoading] =
    useState(false);

  const askQuestion = async () => {

    if (!question.trim()) {
      return;
    }

    setLoading(true);

    try {

      const response =
        await axios.get(
          "http://127.0.0.1:8000/api/rag-query",
          {
            params: {
              employee_id: "EMP001",
              question,
            },
          }
        );

      setAnswer(
        response.data.answer
      );

    } catch (error) {

      console.error(error);

      setAnswer(
        "Unable to generate response."
      );

    } finally {

      setLoading(false);

    }
  };
  return (
    <div>

      <h1>
        🔎 Policy Intelligence
      </h1>

      <div className="card">

        <textarea
          rows="5"
          value={question}
          onChange={(e) =>
            setQuestion(
              e.target.value
            )
          }
          placeholder="Ask a policy question..."
          style={{
            width: "100%",
          }}
        />

        <button
          onClick={askQuestion}
          style={{
            marginTop: "15px",
          }}
        >
          Ask
        </button>

      </div>

      {loading && (
        <div
          className="card"
          style={{
            marginTop: "20px",
          }}
        >
          Generating response...
        </div>
      )}

      {answer && (
        <div
          className="card"
          style={{
            marginTop: "20px",
            whiteSpace: "pre-wrap",
            lineHeight: "1.8",
          }}
        >
          {answer}
        </div>
      )}

    </div>
  );
}