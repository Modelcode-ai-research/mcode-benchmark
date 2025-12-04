Task: Translate the Flask-based REST API (Python) to Spring Boot-based REST API (Java).

Source: The Python implementation is located at `/workspace/src/`
Target: Create the Java implementation in the `/workspace/dst/` directory.

Requirements:
1. Build steps:
   - Build: `mvn clean package -DskipTests`
2. Must be runnable with: `java -jar target/*.jar`
3. The application must read the port from the `SERVER_PORT` environment variable
4. The Java implementation must produce identical API responses to the Python version
5. Ensure the build succeeds without errors
