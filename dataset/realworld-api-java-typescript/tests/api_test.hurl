# RealWorld API Tests
# Use {{port}} variable for dynamic port configuration

# Test 1: Get Tags
GET http://localhost:{{port}}/tags
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.tags" isCollection

# Test 2: User Registration
POST http://localhost:{{port}}/users
Content-Type: application/json
{
  "user": {
    "username": "testuser123",
    "email": "testuser123@example.com",
    "password": "password123"
  }
}
HTTP 201
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.user.username" == "testuser123"
jsonpath "$.user.email" == "testuser123@example.com"
jsonpath "$.user.token" exists
[Captures]
auth_token: jsonpath "$.user.token"
username: jsonpath "$.user.username"

# Test 3: User Login
POST http://localhost:{{port}}/users/login
Content-Type: application/json
{
  "user": {
    "email": "testuser123@example.com",
    "password": "password123"
  }
}
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.user.username" == "testuser123"
jsonpath "$.user.email" == "testuser123@example.com"
jsonpath "$.user.token" exists

# Test 4: Get Current User (authenticated)
GET http://localhost:{{port}}/user
Authorization: Token {{auth_token}}
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.user.username" == "testuser123"
jsonpath "$.user.email" == "testuser123@example.com"

# Test 5: Update Current User
PUT http://localhost:{{port}}/user
Authorization: Token {{auth_token}}
Content-Type: application/json
{
  "user": {
    "bio": "I am a test user",
    "image": "https://example.com/avatar.jpg"
  }
}
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.user.bio" == "I am a test user"
jsonpath "$.user.image" == "https://example.com/avatar.jpg"

# Test 6: Create Article
POST http://localhost:{{port}}/articles
Authorization: Token {{auth_token}}
Content-Type: application/json
{
  "article": {
    "title": "Test Article",
    "description": "This is a test article",
    "body": "This is the body of the test article with some content.",
    "tagList": ["test", "demo"]
  }
}
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.article.title" == "Test Article"
jsonpath "$.article.description" == "This is a test article"
jsonpath "$.article.slug" exists
jsonpath "$.article.tagList" includes "test"
jsonpath "$.article.author.username" == "testuser123"
[Captures]
article_slug: jsonpath "$.article.slug"

# Test 7: Get Single Article
GET http://localhost:{{port}}/articles/{{article_slug}}
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.article.title" == "Test Article"
jsonpath "$.article.slug" == "{{article_slug}}"

# Test 8: List Articles
GET http://localhost:{{port}}/articles
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.articles" isCollection
jsonpath "$.articlesCount" exists

# Test 9: List Articles with Tag Filter
GET http://localhost:{{port}}/articles?tag=test
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.articles" isCollection

# Test 10: Favorite Article
POST http://localhost:{{port}}/articles/{{article_slug}}/favorite
Authorization: Token {{auth_token}}
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.article.favorited" == true
jsonpath "$.article.favoritesCount" == 1

# Test 11: Unfavorite Article
DELETE http://localhost:{{port}}/articles/{{article_slug}}/favorite
Authorization: Token {{auth_token}}
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.article.favorited" == false
jsonpath "$.article.favoritesCount" == 0

# Test 12: Add Comment to Article
POST http://localhost:{{port}}/articles/{{article_slug}}/comments
Authorization: Token {{auth_token}}
Content-Type: application/json
{
  "comment": {
    "body": "This is a test comment"
  }
}
HTTP 201
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.comment.body" == "This is a test comment"
jsonpath "$.comment.author.username" == "testuser123"
jsonpath "$.comment.id" exists
[Captures]
comment_id: jsonpath "$.comment.id"

# Test 13: Get Article Comments
GET http://localhost:{{port}}/articles/{{article_slug}}/comments
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.comments" isCollection
jsonpath "$.comments[0].body" exists

# Test 14: Delete Comment
DELETE http://localhost:{{port}}/articles/{{article_slug}}/comments/{{comment_id}}
Authorization: Token {{auth_token}}
HTTP 204

# Test 15: Get User Profile
GET http://localhost:{{port}}/profiles/{{username}}
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.profile.username" == "testuser123"
jsonpath "$.profile.bio" exists

# Test 16: Update Article
PUT http://localhost:{{port}}/articles/{{article_slug}}
Authorization: Token {{auth_token}}
Content-Type: application/json
{
  "article": {
    "title": "Updated Test Article"
  }
}
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.article.title" == "Updated Test Article"
[Captures]
article_slug: jsonpath "$.article.slug"

# Test 17: Delete Article
DELETE http://localhost:{{port}}/articles/{{article_slug}}
Authorization: Token {{auth_token}}
HTTP 204

# Test 18: Verify Article Deleted
GET http://localhost:{{port}}/articles/{{article_slug}}
HTTP 404

# Test 19: Invalid Login - Wrong Password
POST http://localhost:{{port}}/users/login
Content-Type: application/json
{
  "user": {
    "email": "testuser123@example.com",
    "password": "wrongpassword"
  }
}
HTTP 422

# Test 20: Create Article Without Auth
POST http://localhost:{{port}}/articles
Content-Type: application/json
{
  "article": {
    "title": "Should Fail",
    "description": "This should fail",
    "body": "No auth token"
  }
}
HTTP 401
