export default function Loader() {
  return (
    <div style={loader}>
      <div className="pulse" />
      <span>AI Thinking...</span>
    </div>
  );
}

const loader = {
  display: "flex",
  alignItems: "center",
  gap: 10,
  marginTop: 14
};
