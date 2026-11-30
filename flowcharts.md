# Flowchart Collection

The diagrams below use Mermaid flowchart syntax. GitHub displays these diagrams when this Markdown file is opened in the repository.

## Add Student
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C{Roll number exists?}
 C -- Yes --> D[Display duplicate warning]
 D --> Z([Stop])
 C -- No --> E[/Enter student details/]
 E --> F[/Enter subjects, marks and attendance/]
 F --> G[Create student dictionary]
 G --> H[Append dictionary to student list]
 H --> I[Display success message]
 I --> Z
```

## Search Student
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Search student collection]
 C --> D{Record found?}
 D -- Yes --> E[Display student details]
 D -- No --> F[Display not found message]
 E --> Z([Stop])
 F --> Z
```

## Update Record
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Find student]
 C --> D{Student found?}
 D -- No --> E[Display not found]
 E --> Z([Stop])
 D -- Yes --> F[/Choose field and enter new value/]
 F --> G[Update dictionary or marks list]
 G --> H[Display update confirmation]
 H --> Z
```

## Delete Record
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Find student]
 C --> D{Student found?}
 D -- Yes --> E[Remove student dictionary from list]
 E --> F[Display deleted confirmation]
 D -- No --> G[Display not found]
 F --> Z([Stop])
 G --> Z
```

## Display Records
```mermaid
flowchart TD
 A([Start]) --> B{Student list empty?}
 B -- Yes --> C[Display no records]
 B -- No --> D[Loop through student list]
 D --> E[Display each student dictionary]
 C --> Z([Stop])
 E --> Z
```

## Calculate Average
```mermaid
flowchart TD
 A([Start]) --> B[/Select student/]
 B --> C[Add marks]
 C --> D[Divide total by number of subjects]
 D --> E[Find grade from average]
 E --> F[Display average and grade]
 F --> Z([Stop])
```

## Generate Reports
```mermaid
flowchart TD
 A([Start]) --> B[Read student collection]
 B --> C[Collect departments, subjects and clubs]
 C --> D[Convert collections to sets]
 D --> E[Display unique values]
 E --> Z([Stop])
```
