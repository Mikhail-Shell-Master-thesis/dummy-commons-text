FROM openjdk:25-ea-1-jdk-slim
COPY /build/libs/dummy.commons.text-1.0.0.jar /app.jar
ENTRYPOINT ["java", "-jar", "app.jar"]