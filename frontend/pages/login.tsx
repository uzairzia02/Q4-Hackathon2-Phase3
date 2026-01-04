// pages/login.tsx
import React from 'react';
import Head from 'next/head';
import Header from '../components/Header';
import Footer from '../components/Footer';
import AuthForm from '../components/AuthForm';

const Login: React.FC = () => {
  return (
    <div className="min-h-screen flex flex-col bg-slate-900">
      <Head>
        <title>hackathon-todo - Login</title>
        <meta name="description" content="Login to your account" />
      </Head>

      <Header />

      <main className="flex-grow bg-slate-900 flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
        <AuthForm mode="login" />
      </main>

      <Footer />
    </div>
  );
};

export default Login;