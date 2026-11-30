# OOP 08 · Interfaces

1. **Simple explanation:** A contract listing methods a class must provide.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A USB port: any device that follows the spec fits.

## 5. Code: Python
```python
from typing import Protocol

class Shape(Protocol):
    def area(self) -> float: ...
```

## 5. Code: C# (.NET)
```csharp
interface IShape { double Area(); }
class Square : IShape {
    public double Side;
    public double Area() => Side * Side;
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **interfaces**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain interfaces with an example from one of your own projects.
-
