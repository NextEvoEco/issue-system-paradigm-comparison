# Issue Management System - Frontend

React.js + TypeScript frontend for the Issue Management System.

## Prerequisites

- Node.js 18+
- npm or yarn

## Installation

1. Install dependencies:
```bash
npm install
```

2. Start development server:
```bash
npm run dev
```

The application will be available at `http://localhost:5173`

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run test:e2e` - Run end-to-end tests with Playwright

## Technology Stack

- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **Routing**: React Router v6
- **Styling**: Tailwind CSS
- **State Management**: React hooks (useState, useContext, custom hooks)

## Project Structure

```
frontend/
├── src/
│   ├── components/      # React components
│   │   ├── auth/        # Authentication components
│   │   ├── issues/      # Issue management components
│   │   └── navigation/  # Navigation components
│   ├── context/         # React context providers
│   ├── hooks/           # Custom React hooks
│   ├── services/        # API client services
│   ├── types/           # TypeScript type definitions
│   ├── App.tsx          # Main app component
│   ├── main.tsx         # Application entry point
│   └── index.css        # Global styles
├── index.html           # HTML template
├── package.json         # Dependencies
├── tsconfig.json        # TypeScript configuration
├── vite.config.ts       # Vite configuration
└── tailwind.config.js   # Tailwind CSS configuration
```

## Features

- **Authentication**: Login and registration forms with session management
- **Issue Management**: Create, read, update, and delete issues
- **Comment System**: Add and view comments on issues
- **Issue Discovery**: Filter issues by status and search by title
- **Responsive Design**: Mobile-friendly UI with Tailwind CSS

## API Integration

The frontend communicates with the backend API using:
- RESTful endpoints (`/api/auth/*`, `/api/issues/*`, `/api/issues/{id}/comments`)
- Bearer token authentication
- Centralized API client with error handling

## Environment Variables

Create a `.env` file in the frontend directory:

```
VITE_API_BASE_URL=http://localhost:8000
```

## Building for Production

```bash
npm run build
```

The built files will be in the `dist/` directory.

## Testing

End-to-end tests are written with Playwright and located in `tests/e2e/`.

```bash
npm run test:e2e
```
