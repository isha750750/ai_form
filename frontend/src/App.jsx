import InteractionForm from "./app/components/InteractionForm";
import AIInteraction from "./app/components/AIInteraction";

export default function App() {
  return (
    <div style={layout}>
      <InteractionForm />
      <AIInteraction />
    </div>
  );
}

const layout = {
  display: "grid",
  gridTemplateColumns: "1fr 1fr",
  gap: 20,
  padding: 20,
  height: "100vh"
};
