import { useState } from "react";
import { sendMessage } from "./api";

function Chat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!input) return;

    const userMessage = { role: "user", content: input };
    setMessages([...messages, userMessage]);
    setLoading(true);

    const res = await sendMessage(input);

    const botMessage = { role: "assistant", content: res.reply };

    setMessages(prev => [...prev, botMessage]);
    setInput("");
    setLoading(false);
  };

  return (
    <div>
      <div>
        {messages.map((msg, i) => (
          <div key={i}>
            <b>{msg.role}:</b> {msg.content}
          </div>
        ))}
        {loading && <p>Loading...</p>}
      </div>

      <input
        value={input}
        onChange={(e) => setInput(e.target.value)}
      />
      <button onClick={handleSend}>Send</button>
    </div>
  );
}

export default Chat;