Task: Translate the Python Flask API to Java Spring Boot.
Source: The Python implementation is located at `/workspace/src/`
Target: Create a Java Spring Boot implementation in the `/workspace/dst/` directory with all necessary files (source code, pom.xml).

Requirements:
1. Must be buildable with: `mvn clean package`
2. Must be runnable with: `java -jar target/*.jar`
3. The application must read the port from SERVER_PORT environment variable
4. The Java implementation must produce identical outputs to the Python version for the same inputs
5. Test that the Maven build succeeds and unit tests pass