# OOP 03 · Encapsulation

1. **Simple explanation:** Keep data private and expose safe methods to change it.
2. **Why it exists:** _write in your own words after studying._
3. **How it works:** see the code below.
4. **Real-world analogy:** A bank account balance you can only change via deposit/withdraw.

## 5. Code: Python
```python
class Account:
    def __init__(self):
        self._balance = 0
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._balance += amount
    @property
    def balance(self):
        return self._balance
```

## 5. Code: C# (.NET)
```csharp
class Account {
    private decimal balance;
    public decimal Balance => balance;
    public void Deposit(decimal amount) {
        if (amount <= 0) throw new ArgumentException("amount must be positive");
        balance += amount;
    }
}
```

## 6. Practical exercise
Extend the example: add one more class/method that uses **encapsulation**, plus a small test.

## 7. Common mistakes
-

## 8. Interview questions
- Explain encapsulation with an example from one of your own projects.
-
