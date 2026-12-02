# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a REST API with FastAPI that manages a collection of items using HTTP routes, Pydantic data models, and JSON responses.

## 📝 Tasks

### 🛠️ Set Up the API

#### Description
Create a FastAPI application and define a Pydantic model for items managed by the API.

#### Requirements
Completed program should:

- Import and create a `FastAPI` application
- Define an item model with a name and numeric price
- Include an optional description field
- Include a `/` route that returns a welcome message

### 🛠️ Add Item Routes

#### Description
Implement routes that return and manage items stored in memory.

#### Requirements
Completed program should:

- Provide a `GET /items` route that returns all items
- Provide a `GET /items/{item_id}` route that returns one item
- Return HTTP 404 for an item ID that does not exist
- Provide a `POST /items` route that creates and stores a new item
- Return the newly created item and its assigned ID

### 🛠️ Validate and Update Items

#### Description
Use request models and HTTP methods to validate item data and support updates.

#### Requirements
Completed program should:

- Return validation errors for invalid item data
- Use `PUT /items/{item_id}` to replace or update an existing item
- Return HTTP 404 when updating an item that does not exist
- Demonstrate API documentation through FastAPI's automatic `/docs` page

### 🛠️ Add Deletion and Test the API

#### Description
Complete the API with item deletion and verify its behavior.

#### Requirements
Completed program should:

- Provide a `DELETE /items/{item_id}` route
- Return HTTP 404 when deleting an item that does not exist
- Confirm successful deletion with a clear response
- Test at least one successful request and one 404 response using `/docs` or another API client
