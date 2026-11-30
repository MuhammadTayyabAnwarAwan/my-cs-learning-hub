# OOP 11 · Aggregation

1. **Simple explanation:** An object refers to others it does not own.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A Department has Teachers who exist without it.

## 5. Code: Python
```python
class Teacher: ...

class Department:
    def __init__(self, teachers):
        self.teachers = teachers   # teachers exist independently
```

## 5. Code: C# (.NET)
```csharp
class Teacher { }
class Department {
    public List<Teacher> Teachers { get; }
    public Department(List<Teacher> teachers) { Teachers = teachers; }
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **aggregation**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain aggregation with an example from one of your own projects.
-
