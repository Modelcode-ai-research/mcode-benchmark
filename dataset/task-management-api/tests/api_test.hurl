# Example API test - replace with your actual tests
# Use {{port}} variable for dynamic port configuration

# Test 1: Basic endpoint
GET http://localhost:{{port}}/
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"

# Test 2: Example with query parameter
GET http://localhost:{{port}}/?param=value
HTTP 200
[Asserts]
jsonpath "$.result" exists

# Add more comprehensive tests here:
# - Happy path scenarios
# - Edge cases (empty inputs, special characters)
# - Error cases (404, validation errors)
# - All major endpoints
