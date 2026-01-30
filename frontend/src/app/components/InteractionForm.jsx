import { useSelector } from "react-redux";

export default function InteractionForm() {
  const form = useSelector((s) => s.form);

  return (
    <div style={card}>
      <h2>Interaction Details</h2>

      {Object.entries(form).map(([k, v]) => (
        <div key={k} style={field}>
          <label>{k.toUpperCase()}</label>
          <div style={value}>{v || "—"}</div>
        </div>
      ))}
    </div>
  );
}

const card = {
  background: "rgba(15,23,42,0.8)",
  padding: 24,
  borderRadius: 16,
  border: "1px solid rgba(255,255,255,0.08)",
  height: "100%",
  boxShadow: "0 0 40px rgba(0,0,0,0.6)"
};

const field = { marginBottom: 14 };
const value = {
  padding: 10,
  background: "#020617",
  borderRadius: 8,
  fontSize: 14
};
