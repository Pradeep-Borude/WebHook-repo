import { useEffect, useState } from "react";

function App() {
  const [events, setEvents] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await fetch("http://localhost:5000/events");

        if (!response.ok) {
          throw new Error("Backend responded with error");
        }

        const data = await response.json();
        console.log("Fetched data:", data);
        setEvents(data);
        setError("");
      } catch (err) {
        console.error(err);
        setError("Failed to fetch data from backend");
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 15000); // keep pulling data from MongoDB every 15 seconds
    return () => clearInterval(interval);
  }, []);

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h2>GitHub Repository Activity</h2>

      {error && <p style={{ color: "red" }}>{error}</p>}

      {events.length === 0 && !error && <p>No activity yet</p>}

      {events.map((e, i) => (
        <div
          key={i}
          style={{
            border: "1px solid #ccc",
            marginBottom: "10px",
            padding: "10px",
            borderRadius: "6px"
          }}
        >
          
          <p><b>Action:</b> {e.action}</p>
          <p><b>Author:</b> {e.author}</p>
          <p><b>From:</b> {e.from_branch}</p>
          <p><b>To:</b> {e.to_branch}</p>
          <p><b>Time:</b> {e.timestamp}</p>
        </div>
      ))}
    </div>
  );
}

export default App;
