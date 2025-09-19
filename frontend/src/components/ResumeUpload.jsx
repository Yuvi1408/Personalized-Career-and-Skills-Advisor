import React, { useState } from "react";
import api from "../services/api";

function ResumeUpload() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);

  const handleUpload = async () => {
    if (!file) return;
    const reader = new FileReader();
    reader.onloadend = async () => {
      const content = reader.result;
      const response = await api.post("/resume/parse", { content });
      setResult(response.data);
    };
    reader.readAsText(file);
  };

  return (
    <div className="p-4 border rounded">
      <h2 className="font-bold mb-2">Upload Resume</h2>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button className="bg-blue-600 text-white px-3 py-1 mt-2 rounded" onClick={handleUpload}>
        Upload
      </button>
      {result && (
        <div className="mt-4">
          <h3 className="font-bold">Parsed Resume:</h3>
          <pre>{JSON.stringify(result, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}

export default ResumeUpload;
