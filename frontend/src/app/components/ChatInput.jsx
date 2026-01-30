import { useState } from "react";
import axios from "axios";
import { useDispatch } from "react-redux";
import { setForm } from "../features/formSlice";

export default function ChatPanel() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const dispatch = useDispatch();

  async function sendMessage() {
    if (!input) return;

    const userMsg = { role: "user", text: input };
    setMessages([...messages, userMsg]);

    const res = await axios.post("http://127.0.0.1:8000/chat", {
      message: input,
    });

    dispatch(setForm(res.data));

    setMessages((m) => [
      ...m,
      { role: "assistant", text: "Form updated successfully ✅" },
    ]);

    setInput("");
  }

  return (
    <div style={{ flex: 1, background: "#0f172a", color: "white", padding: 20 }}>
      <h2>AI Assistant</h2>

      <div style={{ height: "70%", overflowY: "auto" }}>
        {messages.map((m, i) => (
          <div key={i} style={{ marginBottom: 10 }}>
            <b>{m.role === "user" ? "You" : "AI"}:</b> {m.text}
          </div>
        ))}
      </div>

      <input
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Describe the interaction..."
        style={{ width: "100%", padding: 10 }}
      />
      <button onClick={sendMessage}>Send</button>
    </div>
  );
}
