import { useState } from "react";
import axios from "axios";

export default function GovernanceAgent() 
{

  const [question, setQuestion] =
    useState("");

  const [response, setResponse] =
    useState("");

  const [loading, setLoading] =
    useState(false);
    const askQuestion = async () => {

        if (!question.trim()) {
          return;
        }
    
        setLoading(true);
    
        try {
    
          const result =
          await axios.get(
            "http://127.0.0.1:8000/api/langgraph-test",
            {
              params: {
                question: question,
              },
            }
          );
              
          setResponse(
            result.data.final_answer
          );
    
        } catch (error) {
    
          console.error(error);
    
          setResponse(
            "Unable to generate response."
          );
    
        } finally {
    
          setLoading(false);
    
        }
      };

      return (

        <div>
    
          <h1>
            🧠 AI Governance Agent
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
              placeholder="Ask a governance question..."
              style={{
                width: "100%"
              }}
            />
    
            <button
              onClick={askQuestion}
              style={{
                marginTop: "15px"
              }}
            >
              Evaluate
            </button>
    
          </div>
          {loading && (

<div
  className="card"
  style={{
    marginTop: "20px"
  }}
>
  Evaluating...
</div>

)}

{response && (

<div
  className="card"
  style={{
    marginTop: "20px",
    whiteSpace:
      "pre-wrap",
    lineHeight: "1.8"
  }}
>
  {response}
</div>

)}

</div>

);
}