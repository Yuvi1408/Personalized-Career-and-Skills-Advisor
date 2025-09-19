import React, { useState } from "react";
import api from "../services/api";

function Onboard() {
  const [name, setName] = useState("");
  const [skills, setSkills] = useState("");

  const handleSubmit = async () => {
    const response = await api.post("/career", {
      skills: skills.split(","),
    });
    console.log(response.data);
    alert("Profile saved successfully!");
  };

  return (
    <div className="p-6 max-w-lg mx-auto">
      <h1 className="text-2xl font-bold mb-4">Onboarding</h1>
      <input
        type="text"
        placeholder="Your Name"
        className="border p-2 w-full mb-2"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />
      <input
        type="text"
        placeholder="Enter your skills (comma separated)"
        className="border p-2 w-full mb-2"
        value={skills}
        onChange={(e) => setSkills(e.target.value)}
      />
      <button
        className="bg-blue-600 text-white px-4 py-2 rounded"
        onClick={handleSubmit}
      >
        Save & Continue
      </button>
    </div>
  );
}

export default Onboard;
