import { useState } from "react";

import Sidebar from "./components/layout/Sidebar";
import Topbar from "./components/layout/Topbar";

import Home from "./pages/Home";
import DiseaseDetection from "./pages/DiseaseDetection";

import "./App.css";

function App() {

  const [activePage, setActivePage] = useState("Dashboard");

  return (
    <div className="app-shell">

      <Sidebar
        activePage={activePage}
        onNavigate={setActivePage}
      />

      <main className="main-content">

        <Topbar activePage={activePage} />

        {activePage === "Dashboard" ? (
          <Home onNavigate={setActivePage} />
        ) : (
          <DiseaseDetection />
        )}

      </main>

    </div>
  );
}

export default App;