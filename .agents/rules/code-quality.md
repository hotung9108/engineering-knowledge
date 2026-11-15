# Code Quality Rules

## Overview

All code within the knowledge base must meet **production-grade quality** standards. Code snippets should go beyond tutorial-level simplicity and reflect best practices for real-world applications.

## Technology Versions

| Technology | Minimum Version |
|---|---|
| Java | 17+ (21 is recommended) |
| Spring Boot | 3.x |
| React | 18+ |
| TypeScript | 5.x |
| Python | 3.11+ |
| Node.js | 20+ |
| Docker | Latest stable |
| Kubernetes | 1.28+ |

## Rules for Code Examples in Markdown

1. **Compilable and Runnable**: Avoid pseudo-code. Do not omit import statements or necessary boilerplate unless explicitly stated.
2. **Language Tags**: Always specify the language for code blocks (e.g., ````java`, ````typescript`, ````python`, ````yaml`, ````bash`).
3. **Explanatory Comments**: Provide clear comments, especially for complex or non-obvious logic.
4. **Naming Conventions**: Strictly adhere to the standard naming conventions of the respective language.
5. **Error Handling**: Code must handle errors appropriately; do not write purely "happy path" logic.
6. **No Hardcoded Secrets**: Always demonstrate the use of environment variables or secure configuration files for sensitive data.

## Rules for Code Templates (12-code-templates/)

### Standard Template Structure

```
template-name/
├── README.md                 <- Instructions: description, prerequisites, usage, and customization
├── src/                      <- Source code
├── docker-compose.yml        <- Docker setup (if applicable)
├── .env.example              <- Environment variables template
└── docs/                     <- Supplementary documentation (optional)
```

### Required Sections in Template README.md

1. **Description**: The purpose of the template.
2. **Prerequisites**: Required software (e.g., Java, Docker).
3. **Quick Start**: Commands to run the application (e.g., `docker-compose up -d` or `mvn spring-boot:run`).
4. **Structure**: Explanation of files and directories.
5. **Customize**: Instructions on adapting the template for specific projects.
6. **Production Notes**: Necessary changes and configurations prior to deploying to a production environment.

## Java and Spring Boot Conventions

- Utilize **constructor injection** (avoid `@Autowired` for field injection).
- Use **records** for Data Transfer Objects (DTOs).
- Use **sealed interfaces** where appropriate to control hierarchies.
- Return **Optional** instead of `null`.
- Centralize exception handling using `@RestControllerAdvice`.
- Enforce validation using `@Valid` and Bean Validation API.
- Use SLF4J and structured logging formats.

## React and TypeScript Conventions

- Use **functional components** exclusively (no class components).
- Abstract reusable logic into **custom hooks**.
- Ensure **TypeScript strict mode** is enabled.
- Use **interfaces** for object shapes and **types** for unions or intersections.
- State management: start simple and scale up as needed (useState -> useReducer -> Context -> Zustand -> Redux).
- Naming: use PascalCase for components and camelCase for functions and variables.

## Python Conventions

- Include **type hints** for all function signatures.
- Use **dataclasses** or **Pydantic** for modeling data.
- Utilize **async/await** for I/O-bound operations.
- Prefer **pathlib** over `os.path` for file system paths.
- Manage virtual environments using **venv** or **poetry**.
