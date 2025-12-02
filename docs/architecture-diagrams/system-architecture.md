# OPR System Architecture Diagrams

## 1. High-Level Architecture

```mermaid
graph TB
    subgraph "External Systems"
        A[Application/System]
        B[Policy Validator]
    end
    
    subgraph "OPR Integration Layer"
        C[OPR Client Library]
        D[Policy Resolution]
        E[Hash Verification]
    end
    
    subgraph "OPR Registry"
        F[Policy Repository]
        G[Schema Validation]
        H[Hash Generation]
    end
    
    A --> C
    B --> C
    C --> D
    D --> F
    F --> G
    F --> H
    G --> E
    H --> E
    E --> C
    C --> A
    C --> B
```

## 2. Policy Resolution Flow

```mermaid
sequenceDiagram
    participant App as Application
    participant Client as OPR Client
    participant Registry as OPR Registry
    
    App->>Client: Request policy by hash
    Client->>Client: Check local cache
    alt Policy not in cache
        Client->>Registry: Fetch policy by hash
        Registry-->>Client: Return policy YAML
        Client->>Client: Verify hash
    end
    Client-->>App: Validated policy
    App->>App: Apply policy to behavior
```

## 3. Integration Scenarios

```mermaid
graph LR
    subgraph "Runtime Validation"
        A1[Application]
        A2[OPR Client]
        A3[Remote Registry]
    end
    
    subgraph "Build-Time Validation"
        B1[CI/CD Pipeline]
        B2[OPR Client]
        B3[Policy Compliance Check]
    end
    
    subgraph "Offline Operation"
        C1[Application]
        C2[Local Policy Cache]
        C3[Embedded Policies]
    end
    
    A1 --> A2
    A2 --> A3
    B1 --> B2
    B2 --> B3
    C1 --> C2
    C2 --> C3
```

## 4. Governance and Moderation

```mermaid
graph TD
    A[Policy Contribution]
    A --> B{Moderation Review}
    B -->|Approved| C[Add to Registry]
    B -->|Rejected| D[Feedback to Contributor]
    C --> E[Generate Hash]
    C --> F[Update Schema]
    E --> G[Verify Integrity]
    F --> G
    G --> H[Registry Updated]
    
    I[Community Review] --> B
    J[Automated Validation] --> B
