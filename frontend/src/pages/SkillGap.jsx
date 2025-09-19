import React, { useState } from "react";
import api from "../services/api";

function SkillGap() {
  const [career, setCareer] = useState("");
  const [gaps, setGaps] = useState([]);

  const handleCheck = async () => {
    const response = await api.post("/career/skill-gap", {
      skills: ["python", "sql"],
      career: career,
    });
    setGaps(response.data.missing_skills);
  };

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-4">Skill Gap Analysis</h1>
      <input
        type="text"
        placeholder="Enter career role"
        className="border p-2 mb-2 w-full"
        value={career}
        onChange={(e) => setCareer(e.target.value)}
      />
      <button
        className="bg-green-600 text-white px-4 py-2 rounded"
        onClick={handleCheck}
      >
        Check Gaps
      </button>
      {gaps.length > 0 && (
        <ul className="mt-4 list-disc pl-6">
          {gaps.map((g, i) => (
            <li key={i}>{g}</li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default SkillGap;
