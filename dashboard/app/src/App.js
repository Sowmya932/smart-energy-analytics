import React from "react";
import axios from "axios";
import { LineChart, Line, XAxis, YAxis, Tooltip } from "recharts";

function App(){
  const [data, setData] = React.useState([]);
  const fetch = async () => {
    // placeholder: fetch predictions
    // axios.post('https://api.example.com/predict', { last_timestamp: '2024-01-01T10:00:00', periods: 24 })
  };
  React.useEffect(()=>{ fetch(); }, []);
  return (
    <div>
      <h1>SECA Dashboard (placeholder)</h1>
      <p>Integrate charts & API calls here.</p>
    </div>
  );
}

export default App;
