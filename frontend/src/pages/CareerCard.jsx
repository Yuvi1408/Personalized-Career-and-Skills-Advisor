import React from "react";

function CareerCard() {
  const careers = [
    { title: "Software Engineer", desc: "Build scalable applications." },
    { title: "Data Scientist", desc: "Analyze data for insights." },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 p-6">
      {careers.map((c, i) => (
        <div key={i} className="border rounded-lg p-4 shadow">
          <h2 className="text-xl font-bold">{c.title}</h2>
          <p>{c.desc}</p>
        </div>
      ))}
    </div>
  );
}

export default CareerCard;
