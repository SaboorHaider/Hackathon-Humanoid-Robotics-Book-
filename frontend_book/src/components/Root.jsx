import React from 'react';
import RAGChatbot from './RAGChatbot';

// Root component to wrap the entire app and include the RAG chatbot
const Root = ({ children }) => {
  return (
    <>
      {children}
      <RAGChatbot />
    </>
  );
};

export default Root;