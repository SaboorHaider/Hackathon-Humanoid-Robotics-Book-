import React, { useState, useEffect } from 'react';
import { submitQuery, getSelectedText, getCurrentPageUrl, validateQueryData } from '../services/api';

// RAG Chatbot Component with backend integration
const RAGChatbot = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([
    { id: 1, text: 'Hello! I\'m your Humanoid Robotics assistant. How can I help you today?', sender: 'bot' }
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const toggleChat = () => {
    setIsOpen(!isOpen);
  };

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    // Get selected text and current page URL for context
    const selectedText = getSelectedText();
    const pageUrl = getCurrentPageUrl();

    // Prepare query data with context
    const queryData = {
      query: inputValue,
      context: selectedText || undefined, // Only include context if there's selected text
      page_url: pageUrl,
      metadata: {
        timestamp: new Date().toISOString(),
        user_agent: navigator.userAgent
      }
    };

    // Validate query data
    const validation = validateQueryData(queryData);
    if (!validation.isValid) {
      const validationError = {
        id: Date.now(),
        text: `Validation error: ${validation.errors.join(', ')}`,
        sender: 'bot'
      };
      setMessages(prev => [...prev, validationError]);
      return;
    }

    // Add user message
    const userMessage = {
      id: Date.now(),
      text: inputValue,
      sender: 'user'
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Call the backend API
      const response = await submitQuery(queryData);

      const botResponse = {
        id: Date.now() + 1,
        text: response.response,
        sender: 'bot',
        sources: response.sources,
        confidence: response.confidence
      };

      setMessages(prev => [...prev, botResponse]);
      setIsLoading(false);
    } catch (error) {
      const errorMessage = {
        id: Date.now() + 1,
        text: `Sorry, I encountered an error: ${error.message || 'Unable to process your request'}`,
        sender: 'bot',
        error_code: error.error_code || 'UNKNOWN_ERROR'
      };
      setMessages(prev => [...prev, errorMessage]);
      setIsLoading(false);
    }
  };

  // Check if we're on the client side before rendering
  const [isClient, setIsClient] = useState(false);

  useEffect(() => {
    setIsClient(true);
  }, []);

  if (!isClient) {
    // Render nothing on the server side to avoid context errors
    return null;
  }

  return (
    <div className={`rag-chatbot-container ${isOpen ? 'open' : 'closed'}`}>
      {/* Chatbot toggle button */}
      <button
        className={`chatbot-toggle ${isOpen ? 'open' : ''}`}
        onClick={toggleChat}
        aria-label={isOpen ? 'Close chat' : 'Open chat'}
        style={{
          backgroundColor: '#25c2a0',
          color: 'white',
          border: 'none',
          borderRadius: '50%',
          width: '60px',
          height: '60px',
          fontSize: '24px',
          cursor: 'pointer',
          position: 'fixed',
          bottom: '20px',
          right: '20px',
          zIndex: '1000',
          boxShadow: '0 4px 12px rgba(0,0,0,0.15)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center'
        }}
      >
        {isOpen ? '✕' : '💬'}
      </button>

      {/* Chatbot window */}
      {isOpen && (
        <div
          className="chatbot-window"
          style={{
            position: 'fixed',
            bottom: '90px',
            right: '20px',
            width: '350px',
            height: '500px',
            backgroundColor: 'white', // Default light mode
            border: '1px solid #ddd',
            borderRadius: '8px',
            boxShadow: '0 4px 12px rgba(0,0,0,0.15)',
            zIndex: '1000',
            display: 'flex',
            flexDirection: 'column',
            fontFamily: 'system-ui, -apple-system, sans-serif'
          }}
        >
          {/* Chat header */}
          <div
            className="chatbot-header"
            style={{
              backgroundColor: '#25c2a0',
              color: 'white',
              padding: '12px 16px',
              borderTopLeftRadius: '8px',
              borderTopRightRadius: '8px',
              fontWeight: 'bold',
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center'
            }}
          >
            <span>Humanoid Robotics Assistant</span>
            <button
              onClick={toggleChat}
              style={{
                background: 'none',
                border: 'none',
                color: 'white',
                fontSize: '18px',
                cursor: 'pointer',
                padding: '0',
                width: '24px',
                height: '24px'
              }}
            >
              ✕
            </button>
          </div>

          {/* Chat messages */}
          <div
            className="chatbot-messages"
            style={{
              flex: 1,
              padding: '16px',
              overflowY: 'auto',
              backgroundColor: '#f9f9f9', // Default light mode
              display: 'flex',
              flexDirection: 'column',
              gap: '12px'
            }}
          >
            {messages.map((message) => (
              <div
                key={message.id}
                className={`message ${message.sender}`}
                style={{
                  alignSelf: message.sender === 'user' ? 'flex-end' : 'flex-start',
                  backgroundColor: message.sender === 'user' ? '#e3f2fd' : '#e8f4fc',
                  color: 'black',
                  padding: '10px 14px',
                  borderRadius: '18px',
                  maxWidth: '80%',
                  wordWrap: 'break-word',
                  fontSize: '14px',
                  lineHeight: '1.4'
                }}
              >
                {message.text}
                {message.sources && message.sources.length > 0 && (
                  <div style={{ fontSize: '12px', marginTop: '4px', color: '#666' }}>
                    Sources: {message.sources.slice(0, 2).join(', ')}
                    {message.sources.length > 2 && ` +${message.sources.length - 2} more`}
                  </div>
                )}
                {message.confidence && (
                  <div style={{ fontSize: '10px', marginTop: '2px', color: '#888' }}>
                    Confidence: {(message.confidence * 100).toFixed(1)}%
                  </div>
                )}
              </div>
            ))}
            {isLoading && (
              <div
                className="loading-message"
                style={{
                  alignSelf: 'flex-start',
                  backgroundColor: '#e8f4fc',
                  color: 'black',
                  padding: '10px 14px',
                  borderRadius: '18px',
                  maxWidth: '80%',
                  fontSize: '14px',
                  lineHeight: '1.4'
                }}
              >
                Thinking...
              </div>
            )}
          </div>

          {/* Chat input */}
          <form
            className="chatbot-input"
            onSubmit={handleSendMessage}
            style={{
              display: 'flex',
              padding: '12px',
              backgroundColor: 'white', // Default light mode
              borderBottomLeftRadius: '8px',
              borderBottomRightRadius: '8px',
              borderTop: '1px solid #eee'
            }}
          >
            <input
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              placeholder="Ask about humanoid robotics... (selected text will be included as context)"
              disabled={isLoading}
              style={{
                flex: 1,
                padding: '10px 12px',
                border: '1px solid #ddd',
                borderRadius: '20px',
                fontSize: '14px',
                backgroundColor: 'white',
                color: 'black'
              }}
            />
            <button
              type="submit"
              disabled={!inputValue.trim() || isLoading}
              style={{
                marginLeft: '8px',
                padding: '10px 16px',
                backgroundColor: '#25c2a0',
                color: 'white',
                border: 'none',
                borderRadius: '20px',
                cursor: 'pointer',
                fontSize: '14px',
                opacity: (!inputValue.trim() || isLoading) ? 0.5 : 1
              }}
            >
              Send
            </button>
          </form>
        </div>
      )}
    </div>
  );
};

export default RAGChatbot;