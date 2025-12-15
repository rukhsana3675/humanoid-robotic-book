import React from 'react';

function ChatbotWidget() {
  return (
    <div style={{ border: '1px solid #ccc', padding: '10px', margin: '20px', borderRadius: '5px' }}>
      <h3>Chatbot Widget (Placeholder)</h3>
      <p>This is a placeholder for the RAG chatbot interface.</p>
      <input type="text" placeholder="Ask me anything about robotics..." style={{ width: '80%', padding: '5px' }} />
      <button style={{ padding: '5px 10px', marginLeft: '5px' }}>Send</button>
      <div style={{ marginTop: '10px', borderTop: '1px solid #eee', paddingTop: '10px' }}>
        <p>Chatbot response will appear here...</p>
      </div>
    </div>
  );
}

export default ChatbotWidget;
