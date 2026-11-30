# OOP 16 · SOLID Principles

1. **Simple explanation:** Five design rules that keep code easy to change.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A team where each person has one clear job.

## 5. Code: Python
```python
# S: one reason to change
class ReportBuilder:
    def build(self, data): ...
class ReportSaver:
    def save(self, report, path): ...
```

## 5. Code: C# (.NET)
```csharp
// D: depend on abstractions
interface IStorage { void Save(string data); }
class ReportService {
    private readonly IStorage storage;
    public ReportService(IStorage storage) { this.storage = storage; }
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **solid principles**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain solid principles with an example from one of your own projects.
-
