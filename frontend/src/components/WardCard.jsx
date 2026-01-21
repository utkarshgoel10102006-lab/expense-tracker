export default function WardCard({ ward }) {
  return (
    <div style={{
      border: "1px solid #ddd",
      padding: "10px",
      borderRadius: "8px"
    }}>
      <h3>{ward.name}</h3>
      <p>Risk: <b>{ward.risk}</b></p>
      <p>Probability: {(ward.probability * 100).toFixed(1)}%</p>
    </div>
  );
}
