# OOP 14 · Access Modifiers

1. **Simple explanation:** public, private, protected, internal control who can see members.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** Rooms in a house: living room vs bedroom vs safe.

## 5. Code: Python
```python
class User:
    def __init__(self):
        self.name = "Ali"      # public
        self._email = "x@y.z"  # protected by convention
        self.__password = "*"  # name-mangled (private)
```

## 5. Code: C# (.NET)
```csharp
class User {
    public string Name = "Ali";
    protected string Email = "x@y.z";
    private string password = "*";
    internal int Id;
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **access modifiers**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain access modifiers with an example from one of your own projects.
-
