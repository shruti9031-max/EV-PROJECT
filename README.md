# EVCSBA
### EV Charging Station Locator & Slot Booking Application

EVCSBA is a technology-driven application designed to simplify the electric vehicle charging experience by providing a centralized platform for discovering EV charging stations, booking charging slots, and managing charging-related activities.

The platform aims to improve accessibility, convenience, and efficiency for EV users through a secure, organized, and user-friendly digital solution.

## Key Features

- **User Authentication:** Secure login, password recovery, and session management.
- **Dashboard:** Centralized overview of user activities and application information.
- **Charging Station Catalog:** Browse and explore available EV charging stations.
- **Slot Booking:** Book and manage charging slots.
- **Wallet Management:** Manage wallet-related activities and transactions.
- **User Verification:** Support user identity verification.
- **Live Chat:** Enable real-time communication and assistance.
- **Notifications:** Receive important updates and alerts.
- **Media Vault:** Manage and store relevant media files.
- **Reports & Analytics:** Access reports and insights related to application activities.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React 18+, TypeScript, Tailwind CSS |
| Backend | Python 3.11+, FastAPI |
| Database | PostgreSQL 16 |
| ORM | SQLAlchemy |
| Caching | Redis |
| Authentication | JWT |
| Notifications | Firebase Cloud Messaging |
| File Storage | Firebase Storage |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Backend Testing | Pytest |
| Frontend Testing | Playwright |

## System Architecture

The application follows a **Modular Monolith Architecture** organized around seven logical service boundaries.

The system uses Clean Layered Architecture to maintain separation of responsibilities, modularity, and maintainability.

### Logical Service Boundaries

1. Identity & Access Management
2. User & Profile Directory
3. Core Catalog & Listing
4. Booking & Ledger Transaction
5. Live Collaboration & Chat
6. Notification Management
7. Analytics & Reporting

### Architectural Layers

- **API Layer:** Handles incoming HTTP requests and API routing.
- **Application Layer:** Manages application workflows and business operations.
- **Domain Layer:** Contains core business rules and domain logic.
- **Repository Layer:** Handles data access and persistence operations.
- **Infrastructure Layer:** Integrates databases and external services.

## Project Structure

```text
EVCSBA/
├── Backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── infrastructure/
│   │   ├── models/
│   │   ├── repositories/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── utils/
│   ├── migrations/
│   └── tests/
│
├── Frontend/
│   ├── public/
│   └── src/
│       ├── components/
│       ├── context/
│       ├── hooks/
│       ├── pages/
│       ├── routes/
│       ├── schemas/
│       ├── services/
│       └── utils/
│
├── database/
│   ├── backups/
│   ├── schemas/
│   └── seeds/
│
├── docs/
│   ├── api/
│   ├── architecture/
│   └── setup/
│
└── scripts/
```

## Database Design

The application uses PostgreSQL for relational data management.

The initial authentication database design includes:

- `users`
- `roles`
- `permissions`
- `user_roles`
- `role_permissions`
- `refresh_sessions`
- `password_reset_tokens`

## Security

Security is an important consideration in the application architecture.

- Secure password hashing.
- JWT-based authentication.
- Access and refresh token management.
- Refresh token rotation and session revocation.
- Login attempt protection and rate limiting.
- Secure handling of environment variables and credentials.
- HTTPS for secure communication in production.

## Quality & Testing

The project uses dedicated testing tools and practices:

- Pytest for backend testing.
- Playwright for frontend end-to-end testing.
- GitHub Actions for automated CI/CD workflows.

## Getting Started

To set up the project locally, ensure the following prerequisites are available:

- Python 3.11 or later
- Node.js and npm
- PostgreSQL 16
- Git

Clone the repository:

```bash
git clone https://github.com/shruti9031-max/EV-PROJECT.git
cd EV-PROJECT
```

Refer to the project documentation for detailed environment configuration and setup instructions.

## Version Control

Git and GitHub are used for source code management and collaborative development.

## License

This project is currently maintained as a software development project. Licensing information can be added when the distribution terms are finalized.

---

**EVCSBA – Making EV Charging More Accessible, Convenient, and Efficient.**