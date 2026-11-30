# OOP 15 · Exception Handling

1. **Simple explanation:** Detect and recover from errors without crashing.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A cash machine that says 'insufficient funds' instead of crashing.

## 5. Code: Python
```python
class InsufficientFunds(Exception):
    pass

try:
    raise InsufficientFunds("balance too low")
except InsufficientFunds as e:
    print("Error:", e)
finally:
    print("done")
```

## 5. Code: C# (.NET)
```csharp
class InsufficientFundsException : Exception {
    public InsufficientFundsException(string m) : base(m) { }
}
try { throw new InsufficientFundsException("balance too low"); }
catch (InsufficientFundsException e) { Console.WriteLine($"Error: {e.Message}"); }
finally { Console.WriteLine("done"); }
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **exception handling**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain exception handling with an example from one of your own projects.
-
