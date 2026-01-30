import InteractionForm from "../components/InteractionForm";
import AIInteraction from "../components/AIInteraction";

export default function LogInteraction() {
  return (
    <div className="app">
      <header className="top">
        <h1>Log HCP Interaction</h1>
        <span>AI-First CRM Screen</span>
      </header>

      <div className="layout">
        <InteractionForm />
        <AIInteraction />
      </div>
    </div>
  );
}
