# OOP 06 · Polymorphism

1. **Simple explanation:** One interface, many implementations.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A 'pay' button that works for card, cash or wallet.

## 5. Code: Python
```python
class Card:
    def pay(self, a): return f"card {a}"
class Cash:
    def pay(self, a): return f"cash {a}"

for method in (Card(), Cash()):
    print(method.pay(100))
```

## 5. Code: C# (.NET)
```csharp
interface IPay { string Pay(decimal a); }
class Card : IPay { public string Pay(decimal a) => $"card {a}"; }
class Cash : IPay { public string Pay(decimal a) => $"cash {a}"; }
foreach (IPay m in new IPay[] { new Card(), new Cash() }) Console.WriteLine(m.Pay(100));
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **polymorphism**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain polymorphism with an example from one of your own projects.
-
