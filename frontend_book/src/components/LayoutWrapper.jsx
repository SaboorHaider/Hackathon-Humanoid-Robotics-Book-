import React from 'react';
import RAGChatbot from './RAGChatbot';

// Layout wrapper to include the RAG chatbot
const LayoutWrapper = ({ children, ...props }) => {
  return (
    <>
      {children}
      <RAGChatbot />
    </>
  );
};

export default LayoutWrapper;