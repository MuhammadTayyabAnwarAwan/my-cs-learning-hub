# OOP 17 · Design Patterns

1. **Simple explanation:** Proven solutions to common design problems (Singleton, Factory, Strategy, Observer, Adapter, Decorator).
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** Standard recipes chefs reuse.

## 5. Code: Python
```python
# Strategy pattern
class Sorter:
    def __init__(self, strategy):
        self.strategy = strategy
    def sort(self, data):
        return self.strategy(data)

Sorter(sorted).sort([3, 1, 2])
```

## 5. Code: C# (.NET)
```csharp
// Singleton pattern
sealed class Config {
    private static readonly Lazy<Config> instance = new(() => new Config());
    public static Config Instance => instance.Value;
    private Config() { }
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **design patterns**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain design patterns with an example from one of your own projects.
-
