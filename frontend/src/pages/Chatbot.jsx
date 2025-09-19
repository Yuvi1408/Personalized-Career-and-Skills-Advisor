import React, { useState } from "react";
import api from "../services/api";

function Chatbot() {
  const [message, setMessage] = useState("");
  const [reply, setReply] = useState("");

  const handleSend = async () => {
    const response = await api.post("/chatbot/chat", { message, language: "en" });
    setReply(response.data.reply);
  };

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold">Chatbot</h1>
      <input
        type="text"
        className="border p-2 w-full mb-2"
        placeholder="Ask something..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />
      <button className="bg-blue-600 text-white px-4 py-2 rounded" onClick={handleSend}>
        Send
      </button>
      {reply && <p className="mt-4 border p-2">{reply}</p>}
    </div>
  );
}

export default Chatbot;
