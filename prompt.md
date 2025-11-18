⏺ Task: Translate the Python Flask API to Java Spring Boot.
  Source: The Python implementation is located at `python_api/`
  Target: Create a Java Spring Boot implementation in the `java_api/` directory with all necessary files (source code, pom.xml, Dockerfile).
  Requirements:
  1. Must be buildable with: `docker build -t java-api -f java_api/Dockerfile java_api`
  2. Must be runnable with: `docker run -p 3000:3000 java-api`
  3. The Java implementation must produce identical outputs to the Python version for the same inputs
  4. The API must be accessible at http://localhost:3000 after deployment