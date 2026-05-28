# Issue Management System - Contract Coding Skill Sample Project

## Project Goal

Build a **minimum viable Issue Management System** as a sample project for Contract Coding Skill.

The system should follow a modern minimalist developer-tool UI style inspired by:

* Linear
* Plane
* Vercel Dashboard

The UI should use:

* top horizontal navigation
* compact enterprise density
* clean spacing
* monochrome-first palette
* soft borders
* subtle shadows
* professional engineering-focused visual language

Avoid:

* glassmorphism
* excessive gradients
* marketing-style SaaS visuals
* oversized spacing

---

# Core Features

## Issue Management

* Create, edit, delete, and view issues
* Issue fields:

  * title
  * description
  * status
  * priority
  * assignee
  * reporter

### Issue Statuses

* Open
* In Progress
* Done

---

## User Authentication

* Username/password login and registration
* Session-based authentication
* Logout functionality

---

## Initial System User

The system MUST automatically create an initial administrator account during database initialization.

Default credentials:

* username: `admin`
* password: `passwd`

The initialization process MUST NOT recreate the account if it already exists.

---

## Comment System

* Add comments to issues
* Display comments:

  * author
  * timestamp

---

## Issue List

* Display all issues
* Filter by status
* Search by title

---

# Database Requirements

## Initial Database Initialization

The project MUST include a dedicated database initialization mechanism.

### Requirements

* Create database schema automatically
* Create required tables
* Insert default initial data
* Create initial administrator account
* Safe to execute multiple times

### Suggested Implementation

```text
backend/scripts/init_db.py
```

or

```bash
make init-db
```

---

## Database Migration

The project MUST include a database migration mechanism for future schema upgrades.

### Requirements

* Support schema version upgrades
* Track migration history
* Support incremental migrations
* Prevent duplicate migration execution
* Suitable for future production deployment

### Suggested Implementation

* Alembic
* SQLAlchemy migration workflow

### Suggested Commands

```bash
make migrate
```

or

```bash
python manage.py migrate
```

---

# UI Requirements

## Navigation

* Top horizontal navigation
* Clear secondary navigation tabs where appropriate
* Minimalist developer-tool style

---

## Tables

* Compact layout
* Readable density
* Subtle hover state
* Soft borders

---

## Forms

* Consistent spacing
* Minimal visual noise
* Unified button/input style

---

## Cards

* Low shadow
* Restrained border radius
* Clean hierarchy

---

## Responsive Design

* Desktop-first design
* Responsive support for tablet/mobile

---

# Technology Stack

## Frontend

* React.js + TypeScript
* Tailwind CSS
* Vite
* shadcn/ui preferred

---

## Backend

* Python FastAPI
* SQLAlchemy
* SQLite (development environment)
* Alembic (database migration)

---

## Authentication

* Session-based authentication

---

# Suggested Project Structure

```text
frontend/
backend/

backend/app/
backend/scripts/
backend/migrations/

frontend/src/components/
frontend/src/pages/
frontend/src/layouts/
```

---

# Success Criteria

* Users can login and logout
* Issues can be fully managed (CRUD)
* Comments can be added and displayed
* Frontend and backend can be deployed independently
* System operates stably
* Database can be initialized automatically
* Database migrations can be executed safely
* Initial administrator account is created automatically
* UI follows a modern minimalist developer-tool style
