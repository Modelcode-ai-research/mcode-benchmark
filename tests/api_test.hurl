# Test 1: Default case - no name parameter should return "Hello World!"
GET http://localhost:3000/
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.message" == "Hello World!"

# Test 2: Custom name parameter
GET http://localhost:3000/?name=Alice
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.message" == "Hello Alice!"

# Test 3: Name with spaces (URL encoded)
GET http://localhost:3000/?name=John%20Doe
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.message" == "Hello John Doe!"

# Test 4: Empty name parameter - should default to World or handle empty string
GET http://localhost:3000/?name=
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.message" exists

# Test 5: Special characters in name
GET http://localhost:3000/?name=Test123
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.message" == "Hello Test123!"

# Test 6: Name with leading/trailing spaces should be trimmed
GET http://localhost:3000/?name=%20Space%20
HTTP 200
[Asserts]
header "Content-Type" contains "application/json"
jsonpath "$.message" == "Hello Space!"
