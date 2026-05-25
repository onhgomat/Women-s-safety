import { useEffect, useState } from "react";
import axios from "axios";

import Navbar from "../components/Navbar";
import DashboardCard from "../components/DashboardCard";
import ThreatTable from "../components/ThreatTable";

function Dashboard() {

  const [threats, setThreats] = useState([]);

  useEffect(() => {
    fetchThreats();
  }, []);

  const fetchThreats = async () => {

    try {

      const response = await axios.get(
        "http://127.0.0.1:8000/threats"
      );

      setThreats(response.data);

    } catch (error) {

      console.error(error);

    }
  };

  return (
    <div>

      <Navbar />

      <div className="container">

        <h1 className="title">
          Women Safety Analytics Dashboard
        </h1>

        <div className="card-grid">

          <DashboardCard
            title="Total Threats"
            value={threats.length}
          />

          <DashboardCard
            title="Active Cameras"
            value="4"
          />

          <DashboardCard
            title="System Status"
            value="Online"
          />

        </div>

        <div className="video-container">

          <img
            src="http://127.0.0.1:8000/video"
            alt="Live Feed"
            className="video-feed"
          />

        </div>

        <ThreatTable threats={threats} />

      </div>

    </div>
  );
}

export default Dashboard;