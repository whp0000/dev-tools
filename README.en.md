# Dev Tools Backend

This is a backend project built with FastAPI, providing features such as a tool list, user authentication, and work record management.

## Project Structure

```
backend/
├── app/
│   ├── auth/              # Modules related to user authentication
│   ├── config/            # Configuration files
│   ├── db/                # Database-related modules
│   ├── models/            # Database models
│   ├── routes/            # Route definitions
│   └── schemas/           # Pydantic model definitions
├── main.py                # Application entry point
└── requirements.txt       # Dependency list
```

## Functional Modules

### User Authentication

- **Registration**: Create a new user.
- **Login**: Obtain an access token.
- **Get Current User**: Validate the token and retrieve current user information.

### Tool List

- **Get Tool List**: Returns mock data for tools.

### Work Record Management

- **Create Record**: Add a new work record.
- **Read Record**: Retrieve work records by date, month, or record ID.
- **Update Record**: Modify an existing work record.
- **Delete Record**: Remove a work record.
- **Query by Month**: Retrieve all work records for a specific month.

## Dependencies

The project depends on the following libraries:

- FastAPI: For building high-performance APIs.
- SQLAlchemy: For database operations.
- Pydantic: For data validation and modeling.
- Bcrypt: For password hashing.
- JWT: For generating and validating access tokens.

## Installation Steps

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Unix or Linux:
     ```bash
     source venv/bin/activate
     ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Initialize the database:
   ```bash
   python app/db/init_db.py
   ```

5. Start the application:
   ```bash
   uvicorn main:app --reload
   ```

## Usage

Visit the `/docs` endpoint to view and test the API documentation.

## Database Configuration

Database configuration can be adjusted via the `Settings` class in `app/config/settings.py`.

## License

This project is licensed under the MIT License.

---

This document provides a basic overview and usage guide for the project. For implementation details, refer to the source code of each module.