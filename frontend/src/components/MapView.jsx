import { MapContainer, TileLayer, Circle } from "react-leaflet";

export default function MapView({ wards }) {
  return (
    <MapContainer center={[28.61, 77.21]} zoom={11} style={{ height: "80vh" }}>
      <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
      {wards.map(w => (
        <Circle
          key={w.id}
          center={[w.lat, w.lon]}
          radius={800}
          pathOptions={{ color: w.risk === "HIGH" ? "red" : "orange" }}
        />
      ))}
    </MapContainer>
  );
}
