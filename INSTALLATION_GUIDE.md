
# Installation Guide

## Prerequisites
- Docker and Docker Compose
- Ollama installed locally (if not using Docker for Ollama)
- Tesseract-OCR system package (for image analysis)

## Steps
1. **Clone the repository**:
   ```bash
   git clone <repo-url>
   cd knowledgeai
   ```

2. **Setup Environment Variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your secret key and database credentials
   ```

3. **Build and Start with Docker Compose**:
   ```bash
   docker-compose up --build
   ```

4. **Access the Application**:
   - Web Interface: `http://localhost:8000`
   - API Docs: `http://localhost:8000/docs`

5. **Initial Setup**:
   - The database schema will be automatically created on first run if using Alembic (not included in this package) or by running the `database/schema.sql` manually.
