# OOP 09 · Abstract Classes

1. **Simple explanation:** A partial class that cannot be created directly; children fill the gaps.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A 'Shape' that has an area, but only circles and squares know how to compute it.

## 5. Code: Python
```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...
    def describe(self):
        return f"area = {self.area()}"
```

## 5. Code: C# (.NET)
```csharp
abstract class Shape {
    public abstract double Area();
    public string Describe() => $"area = {Area()}";
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **abstract classes**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain abstract classes with an example from one of your own projects.
-
