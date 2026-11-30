# OOP 13 · Static Members

1. **Simple explanation:** Members that belong to the class, not to each object.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A counter of how many cars the factory has built.

## 5. Code: Python
```python
class Car:
    count = 0
    def __init__(self):
        Car.count += 1
    @staticmethod
    def wheels():
        return 4
```

## 5. Code: C# (.NET)
```csharp
class Car {
    public static int Count;
    public Car() { Count++; }
    public static int Wheels() => 4;
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **static members**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain static members with an example from one of your own projects.
-
