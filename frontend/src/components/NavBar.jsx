import React from "react";
import { Link } from "react-router-dom";

function NavBar() {
  return (
    <nav className="bg-gray-800 text-white p-4 flex gap-4">
      <Link to="/">Onboard</Link>
      <Link to="/dashboard">Dashboard</Link>
      <Link to="/career">Careers</Link>
      <Link to="/skill-gap">Skill Gap</Link>
      <Link to="/chatbot">Chatbot</Link>
      <Link to="/mock-interview">Mock Interview</Link>
    </nav>
  );
}

export default NavBar;
