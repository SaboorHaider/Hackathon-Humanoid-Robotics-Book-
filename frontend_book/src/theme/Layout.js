import React from 'react';
import OriginalLayout from '@theme-original/Layout';
import RAGChatbot from '../components/RAGChatbot';

// Custom layout wrapper to include the RAG chatbot
export default function Layout(props) {
  return (
    <>
      <OriginalLayout {...props} />
      <RAGChatbot />
    </>
  );
}