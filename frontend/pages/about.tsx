// pages/about.tsx
import React from 'react';
import Head from 'next/head';
import Header from '../components/Header';
import Footer from '../components/Footer';

const About: React.FC = () => {
  return (
    <div className="min-h-screen flex flex-col bg-slate-900">
      <Head>
        <title>hackathon-todo - About</title>
        <meta name="description" content="Learn more about hackathon-todo" />
      </Head>

      <Header />

      <main className="flex-grow bg-slate-900">
        <div className="max-w-4xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
          <div className="bg-slate-800 rounded-lg shadow-xl p-8 border border-slate-700">
            <h1 className="text-3xl font-bold text-slate-100 mb-6">About hackathon-todo</h1>

            <section className="mb-8">
              <h2 className="text-2xl font-semibold text-slate-200 mb-4">What is hackathon-todo?</h2>
              <p className="text-slate-300 mb-4">
                hackathon-todo is a modern, multi-user todo application that transforms a console-based 
                todo app into a full-featured web application with persistent storage and authentication.
              </p>
              <p className="text-slate-300">
                Built with Next.js, FastAPI, and Neon Serverless PostgreSQL, it provides a seamless 
                task management experience with user isolation and security.
              </p>
            </section>

            <section className="mb-8">
              <h2 className="text-2xl font-semibold text-slate-200 mb-4">Features</h2>
              <ul className="list-disc pl-6 text-slate-300 space-y-2">
                <li>User authentication with JWT tokens</li>
                <li>Create, read, update, and delete tasks</li>
                <li>Task filtering and sorting capabilities</li>
                <li>User isolation - each user sees only their own tasks</li>
                <li>Responsive design that works on all devices</li>
                <li>Dark mode support for comfortable viewing</li>
                <li>Secure API with proper validation and error handling</li>
              </ul>
            </section>

            <section className="mb-8">
              <h2 className="text-2xl font-semibold text-slate-200 mb-4">Technology Stack</h2>
              <ul className="list-disc pl-6 text-slate-300 space-y-2">
                <li><strong>Frontend:</strong> Next.js 16.0.10, TypeScript, Tailwind CSS</li>
                <li><strong>Backend:</strong> FastAPI (Python), SQLModel ORM</li>
                <li><strong>Database:</strong> Neon Serverless PostgreSQL</li>
                <li><strong>Authentication:</strong> Better Auth with JWT tokens</li>
                <li><strong>Containerization:</strong> Docker with docker-compose.yml</li>
              </ul>
            </section>

            <section>
              <h2 className="text-2xl font-semibold text-slate-200 mb-4">Architecture</h2>
              <p className="text-slate-300">
                The application follows a spec-driven development approach with a monorepo structure. 
                All specifications are stored in the <code className="bg-slate-700 text-slate-200 px-1 rounded">specs/</code> directory, 
                serving as the central source of truth for the project. The backend enforces user isolation 
                by filtering all database queries by user_id, ensuring data privacy between users.
              </p>
            </section>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
};

export default About;