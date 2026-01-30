import { useState } from "react";
import { useDispatch } from "react-redux";
import { setForm } from "../features/formSlice";
import axios from "axios";
import Loader from "./Loader";

export default function AIInteraction() {
  const [text, setText] = useState("");
  const [loading, setLoading] = useState(false);
  const dispatch = useDispatch();

  async function send() {
    if (!text.trim()) return;

    setLoading(true);
    const res = await axios.post("http://localhost:8000/analyze", {
      text
    });
    dispatch(setForm(res.data));
    setLoading(false);
  }

  return (
    <div style={card}>
      <h2>AI Assistant</h2>

      <textarea
        placeholder="Describe your interaction naturally..."
        value={text}
        onChange={(e) => setText(e.target.value)}
        style={textarea}
      />

      <button onClick={send} style={button}>
        Analyze Interaction
      </button>

      {loading && <Loader />}
    </div>
  );
}

const card = {
  background: "rgba(2,6,23,0.85)",
  padding: 24,
  borderRadius: 16,
  border: "1px solid rgba(255,255,255,0.08)",
  height: "100%",
};

const textarea = {
  width: "100%",
  height: 120,
  marginBottom: 12,
  background: "#020617",
  color: "#fff",
  borderRadius: 10,
  padding: 12,
  border: "none"
};

const button = {
  padding: "12px 20px",
  background: "linear-gradient(135deg,#6366f1,#22d3ee)",
  border: "none",
  borderRadius: 10,
  fontWeight: 600,
  cursor: "pointer"
};
