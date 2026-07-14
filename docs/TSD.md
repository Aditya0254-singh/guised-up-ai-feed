# Technical Solution Document

# AI-First Social Feed Platform

**Candidate:** Aditya Kumar Singh

**Assignment:** AI-First Social Feed Platform

**Repository Structure**

```
Guised-Up/
│
├── backend/        # Laravel Backend
├── ai-service/     # FastAPI AI Service
├── mobile/         # React Native Frontend
├── docs/
│     └── TSD.md
└── sql/
      └── queries.sql
```

---

# 1. Introduction

## Objective

The objective of this project is to design and develop an AI-first social feed platform capable of delivering meaningful content instead of engagement-driven content.

Unlike traditional social media platforms that prioritize popularity metrics such as likes and comments, this system attempts to surface posts based on semantic similarity, relationship strength, authenticity, and recency.

The system has been designed using a microservice architecture where the application logic and AI logic remain completely separated.

---

# 2. Problem Statement

Traditional social media feeds are optimized primarily for engagement.

This often leads to:

- Viral but low-quality content
- Clickbait
- Echo chambers
- Poor content discovery
- Low relevance for users

The goal of this assignment is to create a feed ranking system that uses Artificial Intelligence to recommend content that is:

- Relevant
- Authentic
- Relationship-aware
- Recent

instead of simply maximizing user engagement.

---

# 3. Proposed Solution

The solution is divided into three independent layers.

## Application Layer

Responsible for:

- User Authentication
- Feed APIs
- Post Management
- Interaction Recording
- Database Operations

Technology:

- Laravel 13
- PostgreSQL
- Sanctum Authentication

---

## AI Layer

Responsible for:

- Embedding Generation
- Semantic Search
- Feed Ranking

Technology:

- FastAPI
- Sentence Transformers
- Python

---

## Presentation Layer

Responsible for displaying:

- Feed
- Search
- Reactions

Technology:

- React Native

---

# 4. System Architecture

```
                React Native
                     │
                     │ REST API
                     ▼
             Laravel Backend
      ------------------------------
      Authentication
      Feed APIs
      Search APIs
      Post APIs
      Interaction APIs
      Database Layer
      ------------------------------
               │
        PythonAIClient
               │ HTTP
               ▼
          FastAPI AI Service
      ------------------------------
      Embedding Service
      Semantic Search
      Feed Ranking
      Authenticity Analysis
      Relationship Analysis
      ------------------------------
               │
               ▼
          PostgreSQL Database
```

The Laravel backend acts as the primary application server.

Whenever AI functionality is required, Laravel communicates with the FastAPI service using HTTP requests through the PythonAIClient service.

This separation ensures that AI logic remains independent from application logic, making the architecture easier to maintain and scale.

---

# 5. Technology Stack

## Backend

- Laravel 13
- PHP 8.3
- Sanctum
- PostgreSQL
- Eloquent ORM

---

## AI Service

- FastAPI
- Python 3.11
- Sentence Transformers
- NumPy
- Pydantic

---

## Frontend

- React Native
- TypeScript

---

## Database

- PostgreSQL

---

## Development Tools

- VS Code
- Laragon
- pgAdmin
- Composer
- npm
- Git
- Swagger UI

---

# 6. Project Structure

```
Guised-Up/

backend/
    app/
    database/
    routes/
    resources/

ai-service/
    app/
        api/
        services/
        schemas/
        core/

mobile/
    src/
        components/
        hooks/
        screens/
        services/
        constants/
        types/

docs/
    TSD.md

sql/
    queries.sql
```

The project follows separation of concerns where each module has a clearly defined responsibility.

- Backend manages business logic.
- AI Service manages machine learning operations.
- Mobile project handles presentation logic.
```

# 7. Backend Architecture

The backend is implemented using Laravel 13 and follows a layered architecture to ensure separation of concerns and maintainability.

The application is divided into:

- Controllers
- Services
- Models
- Resources
- Database Layer

Instead of placing business logic directly inside controllers, controllers delegate responsibilities to service classes. This makes the codebase modular, easier to test, and easier to extend.

The backend is responsible for:

- User authentication
- Post creation
- Feed generation
- Search endpoints
- Recording user interactions
- Communication with the AI microservice

---

## Backend Request Flow

```
HTTP Request

      │

      ▼

Route

      │

      ▼

Controller

      │

      ▼

Service Layer

      │

      ├──────────────► Database

      │

      └──────────────► PythonAIClient

                           │

                           ▼

                    FastAPI AI Service
```

Controllers remain lightweight and contain minimal logic. Business rules are implemented inside services, while Eloquent models handle persistence.

---

# 8. AI Service Architecture

To keep AI functionality independent of the application layer, a dedicated FastAPI microservice was implemented.

The AI service exposes REST APIs that Laravel consumes whenever AI processing is required.

Implemented endpoints include:

- Health Check
- Embedding Generation
- Semantic Search
- Feed Ranking

Each responsibility is implemented in an independent service class.

```
FastAPI

│

├── Embedding Service

├── Search Service

├── Ranking Service

├── Relationship Service

└── Authenticity Service
```

This architecture allows AI models to evolve independently without requiring changes to the Laravel application.

---

# 9. Database Design

The application uses PostgreSQL as the primary relational database.

The schema consists of four primary entities.

## Users

Stores user information required for authentication and ownership of content.

Main attributes include:

- id
- name
- email
- password
- timestamps

---

## Posts

Represents user-generated content.

Attributes include:

- id
- user_id
- content
- timestamps

Each post belongs to one user.

---

## Embeddings

Stores AI embeddings associated with posts.

Attributes include:

- id
- post_id
- model_name
- vector
- timestamps

Each post has one embedding generated by the AI service.

---

## Interactions

Tracks user engagement.

Supported interaction types include:

- Reaction
- Reply

Each interaction records:

- user_id
- post_id
- interaction_type

These records are later used by the relationship scoring algorithm.

---

# 10. Entity Relationship Diagram

```
Users

  │

  │ 1

  │

  ▼

Posts

  │

  │ 1

  │

  ▼

Embeddings



Users

  │

  │

  ▼

Interactions

  ▲

  │

Posts
```

Relationships

- One User → Many Posts
- One User → Many Interactions
- One Post → One Embedding
- One Post → Many Interactions

---

# 11. REST API Design

The backend exposes RESTful APIs for all major operations.

### Authentication

POST

```
/api/register
```

Registers a new user.

---

POST

```
/api/login
```

Authenticates the user and issues a Sanctum token.

---

POST

```
/api/logout
```

Invalidates the current authentication token.

---

### Feed

GET

```
/api/feed
```

Returns ranked feed posts.

---

### Search

GET

```
/api/search
```

Returns semantically relevant posts matching the search query.

---

### Posts

POST

```
/api/posts
```

Creates a new post.

After persistence, Laravel forwards the content to the AI service for embedding generation.

---

### Interactions

POST

```
/api/interactions
```

Records reactions or replies and contributes to future relationship scoring.

---

# 12. Authentication

Authentication is implemented using Laravel Sanctum.

The flow is:

```
User

↓

Login API

↓

Sanctum

↓

Access Token

↓

Protected APIs
```

Protected endpoints require authentication before allowing:

- Creating posts
- Recording interactions
- Viewing personalized feeds

This keeps user-specific operations secure while allowing the AI service to remain stateless.

---

# 13. Communication Between Laravel and AI Service

Laravel communicates with FastAPI through a dedicated service named **PythonAIClient**.

Responsibilities include:

- Sending text for embedding generation
- Performing semantic search
- Requesting ranked feed results

Communication occurs over HTTP using JSON payloads.

Example workflow:

```
Create Post

↓

Laravel

↓

PythonAIClient

↓

POST /embeddings

↓

FastAPI

↓

Embedding Generated

↓

Response Returned

↓

Laravel Continues Processing
```

This design keeps AI responsibilities isolated from application logic and follows a microservice-oriented architecture.

```

# 14. AI-Powered Feed Ranking

The core objective of the platform is to rank posts based on meaningful relevance rather than popularity. Instead of relying solely on likes or comments, the ranking algorithm combines multiple signals to determine the most valuable content for each user.

The implemented ranking approach considers four independent signals:

- Relationship Strength
- Semantic Relevance
- Freshness
- Authenticity

Each signal produces a normalized score between **0** and **1**, after which a weighted average is calculated.

```
Final Score =
(Relationship × Wr)
+
(Semantic × Ws)
+
(Freshness × Wf)
+
(Authenticity × Wa)
```

Where:

- Wr = Relationship Weight
- Ws = Semantic Weight
- Wf = Freshness Weight
- Wa = Authenticity Weight

The weighted score determines the ordering of posts returned to the user.

---

# 15. Relationship Scoring

Relationship scoring attempts to estimate how closely connected two users are.

Rather than relying on followers or friend lists, the system considers interaction history.

Examples include:

- Replies
- Reactions
- Previous conversations

Users who interact more frequently receive a higher relationship score.

Benefits include:

- Better personalization
- Increased relevance
- More meaningful content discovery

---

# 16. Semantic Search

Traditional keyword search fails when users describe the same idea using different words.

For example:

Query:

```
Football
```

Matching posts:

```
I enjoy soccer every weekend.
```

Although the keywords differ, the meaning is similar.

To solve this problem, semantic search converts text into dense vector embeddings and compares vectors using similarity instead of exact keyword matching.

Advantages include:

- Better search quality
- Synonym understanding
- Context awareness
- Improved relevance

---

# 17. Embedding Generation

Whenever a new post is created, its textual content is converted into a numerical vector representation.

Embedding generation is handled by the FastAPI service using a Sentence Transformer model.

Workflow:

```
Create Post

↓

Laravel

↓

PythonAIClient

↓

FastAPI

↓

Sentence Transformer

↓

Embedding Vector

↓

Stored in Database
```

These embeddings are later reused for semantic search and feed ranking.

---

# 18. Authenticity Analysis

Popularity alone does not necessarily indicate high-quality content.

An authenticity score is computed using lightweight heuristics that attempt to identify whether a post appears meaningful or spam-like.

The current implementation evaluates characteristics such as:

- Text quality
- Extremely repetitive content
- Very short posts
- Suspicious posting patterns

Authenticity contributes to the final ranking score and helps reduce low-value content.

---

# 19. Feed Generation Pipeline

The complete feed generation process follows these stages:

```
User Opens Feed

↓

Laravel Feed API

↓

Retrieve Candidate Posts

↓

Send Candidates to AI Service

↓

Relationship Score

↓

Semantic Score

↓

Freshness Score

↓

Authenticity Score

↓

Weighted Ranking

↓

Sorted Feed Returned

↓

Displayed to User
```

Separating ranking into multiple independent stages makes the algorithm easier to maintain and extend.

---

# 20. Why FastAPI Was Chosen

The AI functionality was implemented as an independent FastAPI service instead of directly inside Laravel.

Reasons include:

- Better separation of concerns
- Python ecosystem support for machine learning
- Easier integration with AI libraries
- Independent scalability
- Faster experimentation with AI models

Laravel remains responsible for business logic while FastAPI focuses solely on AI computations.

---

# 21. AI Tools Used During Development

Artificial intelligence tools were used to accelerate development while maintaining manual review and integration.

The following tools assisted during implementation:

- ChatGPT
- Claude AI

AI assistance was used for:

- Architecture planning
- Code scaffolding
- API design suggestions
- Documentation drafting
- Refactoring ideas

All generated code was manually reviewed, integrated, debugged, and adapted to fit the project architecture.

---

# 22. Design Decisions

Several architectural decisions were made during development.

### Microservice Architecture

Separating Laravel and FastAPI keeps AI independent from application logic.

---

### PostgreSQL

Chosen for its reliability, relational capabilities, and compatibility with structured application data.

---

### Layered Backend

Controllers remain lightweight while business logic is delegated to services.

---

### REST APIs

Simple REST endpoints enable communication between the frontend, backend, and AI service.

---

### Modular AI Services

Embedding generation, search, ranking, and authenticity analysis are implemented as separate services to improve maintainability.

---

# 23. Assumptions

The implementation makes the following assumptions:

- Users authenticate before accessing personalized feeds.
- Every post can generate an embedding.
- AI service remains stateless.
- Ranking weights are configurable.
- Interaction history grows over time and improves personalization.

These assumptions simplify the current implementation while allowing future enhancements.

```

# 24. Security Considerations

Security was considered during the design of the application.

The following measures were implemented:

- Laravel Sanctum for API authentication.
- Password hashing using Laravel's built-in hashing mechanism.
- Route protection for authenticated endpoints.
- Separation of AI service from application logic.
- Environment variables used for sensitive configuration.

Future improvements include:

- API rate limiting
- Refresh tokens
- Input validation hardening
- AI request authentication
- Request logging and monitoring

---

# 25. Error Handling

Both backend services include centralized error handling.

## Laravel

The backend returns standardized JSON error responses for:

- Authentication failures
- Validation failures
- Database exceptions
- Missing resources

This ensures clients always receive predictable API responses.

---

## FastAPI

The AI service validates incoming request payloads using Pydantic schemas.

Errors such as:

- Missing fields
- Invalid request format
- Invalid ranking payloads

are returned with meaningful HTTP status codes.

This improves debugging and simplifies client integration.

---

# 26. Performance Considerations

Several design choices were made to improve performance.

### Pagination

The feed endpoint supports pagination to avoid loading all posts at once.

Benefits include:

- Faster response times
- Reduced memory usage
- Better scalability

---

### Independent AI Service

Running AI logic in a separate FastAPI service prevents heavy AI computations from blocking Laravel request processing.

---

### Modular Services

Embedding generation, search, ranking, and relationship scoring are separated into dedicated services.

This allows future optimization of individual components without affecting the rest of the application.

---

### Future Vector Indexing

The current architecture is designed to support pgvector or other vector databases in future versions for efficient similarity search on large datasets.

---

# 27. Challenges Faced

During development, several technical challenges were encountered.

These included:

- Configuring PostgreSQL with Laravel.
- Integrating Laravel and FastAPI.
- Managing project structure across multiple services.
- Designing AI endpoints with clear API contracts.
- Organizing the React Native frontend structure.
- Balancing development time with assignment scope.

Each challenge was addressed by keeping the architecture modular and isolating responsibilities across services.

---

# 28. Limitations

The current implementation intentionally focuses on the scope of the technical assignment.

Known limitations include:

- Basic authentication flow.
- Simplified relationship scoring.
- Lightweight authenticity heuristics.
- Placeholder semantic scoring weights.
- Mobile application source prepared but not production optimized.
- Ranking algorithm designed for demonstration rather than large-scale deployment.

These trade-offs allowed completion of the required functionality within the assignment timeline.

---

# 29. Future Enhancements

Several improvements could be implemented in future versions.

## AI

- Personalized user embeddings
- Learning ranking weights from user interactions
- Multi-modal embeddings for images
- LLM-generated post summaries
- Content moderation using AI

---

## Backend

- Redis caching
- Queue-based embedding generation
- Background workers
- Notification service
- API versioning

---

## Mobile

- User authentication screens
- Profile management
- Image uploads
- Push notifications
- Offline support
- Dark mode

---

## Infrastructure

- Docker containerization
- CI/CD pipeline
- Cloud deployment
- Monitoring dashboards
- Automated testing

---

# 30. Testing Strategy

The project was validated using multiple approaches.

## Backend

- API route verification
- Database migration testing
- Authentication testing
- CRUD endpoint verification

---

## AI Service

- Health endpoint testing
- Embedding endpoint validation
- Semantic search validation
- Feed ranking endpoint testing
- Swagger API testing

---

## Integration

Laravel and FastAPI were designed to communicate through REST APIs using JSON payloads, enabling independent development and testing of each service.

---

# 31. Conclusion

This project demonstrates the design and implementation of an AI-first social feed platform using a modern microservice architecture.

The solution separates application logic from AI computation by combining Laravel and FastAPI, while PostgreSQL serves as the persistent data layer and React Native provides the mobile interface.

Rather than prioritizing engagement metrics alone, the proposed ranking strategy combines relationship strength, semantic relevance, freshness, and authenticity to surface more meaningful content.

The architecture is modular, extensible, and designed to accommodate future improvements such as vector databases, advanced recommendation models, and personalized AI ranking.

Overall, the implementation satisfies the primary objectives of the assignment while providing a strong foundation for future enhancements.

---

# References

1. Laravel Documentation — https://laravel.com/docs
2. FastAPI Documentation — https://fastapi.tiangolo.com
3. PostgreSQL Documentation — https://www.postgresql.org/docs
4. React Native Documentation — https://reactnative.dev/docs
5. Sentence Transformers Documentation — https://www.sbert.net