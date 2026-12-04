# Program Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Display main menu]
    B --> C{User choice}
    C -->|1 Calculate| D[Enter material and test data]
    D --> E{Inputs valid and positive?}
    E -->|No| F[Show validation message]
    F --> D
    E -->|Yes| G[Calculate area]
    G --> H[Calculate stress and strain]
    H --> I[Calculate apparent modulus]
    I --> J[Display results]
    J --> K[Append results to text file]
    K --> B
    C -->|2 History| L[Display session history]
    L --> B
    C -->|3 Exit| M([End])
    C -->|Other| N[Show invalid choice]
    N --> B
```
