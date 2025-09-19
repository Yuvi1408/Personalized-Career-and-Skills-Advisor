import React, { useState } from "react";

function LanguageSelector({ onChange }) {
  const [lang, setLang] = useState("en");

  const handleChange = (e) => {
    setLang(e.target.value);
    onChange(e.target.value);
  };

  return (
    <select className="border p-2" value={lang} onChange={handleChange}>
      <option value="en">English</option>
      <option value="ta">Tamil</option>
      <option value="hi">Hindi</option>
    </select>
  );
}

export default LanguageSelector;
