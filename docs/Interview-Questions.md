How do you structure APIs?
How do you handle asynchronous workloads?
How do you design scalable services?
How do you manage configurations securely?
How do you version APIs without breaking clients?
Why did you choose PostgreSQL over MongoDB?

Why did you use Redis?

Why are you using Celery instead of FastAPI Background Tasks?

Why did you externalize configurations?

Why did you choose an Agent architecture over a simple RAG pipeline?

What is SQLAlchemy Session?
What is sessionmaker()?
Why are we using autocommit=False?
Why are we using autoflush=False?
Why shouldn't all users share the same database session?
What problem does Dependency Injection solve in FastAPI?

What is ORM?
Why are we using SQLAlchemy?
What is mapped_column()?
What is Mapped[]?
Why are we keeping created_at and updated_at fields?
Why shouldn't passwords be stored as plain text?
What is a Primary Key?
Why are we keeping role and is_active?
Why bcrypt?

Answer:

bcrypt is a one-way hashing algorithm specifically designed for password storage. It adds salt automatically and is computationally expensive, making brute-force attacks difficult.

"How does authentication work in your application?"

You can confidently answer:

1. User registers.
2. Password is hashed using bcrypt.
3. User logs in using email and password.
4. Password is verified using Passlib.
5. A JWT token is generated using python-jose.
6. The client sends the token in the Authorization header.
7. Protected endpoints validate the token.
8. RBAC determines what resources the user can access.