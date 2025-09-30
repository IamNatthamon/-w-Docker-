import React, { useEffect, useState } from 'react';

function App() {
  const [detections, setDetections] = useState([]);

  useEffect(() => {
    fetch('http://localhost:8000/detections?limit=6')
      .then(res => res.json())
      .then(data => setDetections(data));
  }, []);

  return (
    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '20px', padding: '20px' }}>
      {detections.map(d => (
        <div key={d.id} style={{ border: '1px solid #ccc', borderRadius: '10px', padding: '10px' }}>
          <div><b>Status:</b> {d.label}</div>
          <div><img src={`http://localhost:8000/${d.image_path}`} alt='detection' style={{ width: '100%' }}/></div>
          <div><b>Confidence:</b> {d.confidence.toFixed(2)}</div>
        </div>
      ))}
    </div>
  );
}

export default App;
