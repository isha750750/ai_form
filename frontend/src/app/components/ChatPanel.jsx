import axios from "axios";
import { useDispatch } from "react-redux";
import { setForm } from "../features/formSlice";

export default function ChatPanel() {
  const dispatch = useDispatch();

  async function send(msg) {
    const res = await axios.post("http://127.0.0.1:8000/chat", { input: msg });
    dispatch(setForm(res.data.form));
  }

  return (
    <div style={{ flex: 1, padding: "20px", background: "#2e2e4f", color: "white" }}>
      <h2>AI Assistant</h2>
      <textarea
        placeholder="Type your interaction here..."
        onBlur={(e) => send(e.target.value)}
        style={{ width: "100%", height: "300px" }}
      />
    </div>
  );
}
