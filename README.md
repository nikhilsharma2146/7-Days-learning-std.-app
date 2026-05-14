# 7Days AI Mastery - Education Platform

A production-ready full-stack education platform built with Next.js 14, Master Generative AI, Prompt Engineering, and Contextual Engineering.

## Tech Stack
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS + Framer Motion + GSAP
- **3D**: Three.js (Neural Particle Network)
- **Database**: MongoDB + Mongoose
- **Auth**: NextAuth.js (Student & Mentor roles)
- **AI**: OpenAI API (GPT-4o)
- **Real-time**: Socket.io + Simple-Peer (WebRTC)

## Features
- **7-Day Dynamic Curriculum**: Video lectures, reading, interactive diagrams, and quizzes.
- **AI Mentor**: Streaming GPT-4o assistant for real-time help.
- **XP & Leveling System**: Gamified learning with streaks and leaderboards.
- **Mentor Dashboard**: Student analytics, AI content generator, and live class controls.
- **WebRTC Screen Sharing**: Peer-to-peer live teaching capabilities.
- **Canvas Certificate**: Dynamic generation and download of mastery certificates.
- **AI Resume Builder**: Context-aware resume optimization with jsPDF export.

## Setup Instructions

### 1. Environment Variables
Create a `.env.local` file with the following:
```env
MONGODB_URI=your_mongodb_connection_string
NEXTAUTH_SECRET=your_nextauth_secret
NEXTAUTH_URL=http://localhost:3000

GOOGLE_CLIENT_ID=your_google_id
GOOGLE_CLIENT_SECRET=your_google_secret

OPENAI_API_KEY=your_openai_api_key

NEXT_PUBLIC_SOCKET_URL=http://localhost:3001
```

### 2. Installation
```bash
npm install
```

### 3. Run Development Server
```bash
npm run dev
```

### 4. Seed Data (Optional)
Create a student account and add `xp` in MongoDB to see yourself on the leaderboard.

## Deployment

### 🚀 Full Website (Next.js)
The full-featured platform is optimized for deployment on **Netlify** or **Vercel**.

[![Deploy to Netlify](https://www.netlify.com/img/deploy/button.svg)](https://app.netlify.com/start/deploy?repository=https://github.com/nikhilsharma2146/7-Days-learning-app)
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/nikhilsharma2146/7-Days-learning-app)

> **Important**: After deploying, make sure to add your environment variables (from `.env.local`) in the provider's dashboard.

### 🤖 Streamlit Version (Python)
We have also included a Streamlit version of the dashboard for quick AI-powered insights.

1. Connect this repo to [Streamlit Cloud](https://share.streamlit.io/).
2. Point to the `app.py` file.
3. Add your `OPENAI_API_KEY` in the Streamlit secrets.

---
Built with ❤️ by the 7Days AI Team. Master the Future.
