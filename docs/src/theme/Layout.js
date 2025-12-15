import React from 'react';
import Layout from '@theme-original/Layout';
import ChatbotWidget from '../components/ChatbotWidget'; // Adjust path if needed

export default function LayoutWrapper(props) {
  return (
    <>
      <Layout {...props} />
      <ChatbotWidget />
    </>
  );
}
