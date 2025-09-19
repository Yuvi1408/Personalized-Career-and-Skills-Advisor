import React, { useState } from "react";
import api from "../services/api";

function MockInterview() {
  const [question] = useState("Tell me about yourself.");
  const [answer, setAnswer] = useState("");
  const [feedback, setFeedback] = useState("");

  const handleSubmit = async () => {
    const response = await api.post("/interview/answer", {
      question,
      answer,
    });
    setFeedback(response.data.feedback);
  };

  return (
    <div className="p-6 max-w-lg mx-auto">
      <h1 className="text-2xl font-bold mb-4">Mock Interview</h1>
      <p className="mb-2">Question: {question}</p>
      <textarea
        className="border p-2 w-full mb-2"
        rows="4"
        placeholder="Type your answer..."
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
      />
      <button className="bg-purple-600 text-white px-4 py-2 rounded" onClick={handleSubmit}>
        Submit
      </button>
      {feedback && <p className="mt-4 border p-2">{feedback}</p>}
    </div>
  );
}

export default MockInterview;
