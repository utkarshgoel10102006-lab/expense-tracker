import MapView from "../components/MapView";

export default function Dashboard() {
  const wards = [
    { id: 1, lat: 28.6, lon: 77.2, risk: "HIGH" },
    { id: 2, lat: 28.7, lon: 77.1, risk: "MEDIUM" },
  ];

  return (
    <div>
      <h1 className="text-2xl font-bold">Delhi Flood Risk Dashboard</h1>
      <MapView wards={wards} />
    </div>
  );
}
