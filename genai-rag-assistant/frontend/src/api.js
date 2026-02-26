export async function sendMessage(message) {
    const sessionId =
      localStorage.getItem("sessionId") ||
      Math.random().toString(36).substring(7);
  
    localStorage.setItem("sessionId", sessionId);
  
    const response = await fetch("http://localhost:8000/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ sessionId, message })
    });
  
    return await response.json();
  }