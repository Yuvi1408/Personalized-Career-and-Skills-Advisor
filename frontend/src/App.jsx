import { Routes, Route } from "react-router-dom";
import NavBar from "./components/NavBar";
import Onboard from "./pages/Onboard";
import Dashboard from "./pages/Dashboard";
import CareerCard from "./pages/CareerCard";
import SkillGap from "./pages/SkillGap";
import Chatbot from "./pages/Chatbot";
import MockInterview from "./pages/MockInterview";

export default function App() {
  return (
    <div className="min-h-screen">
      <NavBar />
      <main className="p-6">
        <Routes>
          <Route path="/" element={<Onboard />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/career-card" element={<CareerCard />} />
          <Route path="/skill-gap" element={<SkillGap />} />
          <Route path="/chatbot" element={<Chatbot />} />
          <Route path="/mock-interview" element={<MockInterview />} />
        </Routes>
      </main>
    </div>
  );
}
