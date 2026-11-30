# OOP 04 · Abstraction

1. **Simple explanation:** Show what an object does, hide how it does it.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** Driving a car without knowing how the engine works.

## 5. Code: Python
```python
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount): ...
```

## 5. Code: C# (.NET)
```csharp
abstract class PaymentMethod {
    public abstract void Pay(decimal amount);
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **abstraction**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain abstraction with an example from one of your own projects.
-
