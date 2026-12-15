# Weekly Step Tracker

## About This Project

Weekly Step Tracker is a simple Python practice project I built while studying Chapter 2 of *Automate the Boring Stuff with Python*.

The program asks the user to set a daily step goal and enter their step counts for seven days. It then calculates the total steps, the daily average, and the number of days the goal was achieved.

I built this project to practise Python fundamentals, understand how loops and conditional statements work, and improve my programming logic.

## How It Works

1. The user enters a daily step goal.
2. A `for` loop collects step counts for seven days.
3. An `if` statement checks whether the daily goal has been achieved.
4. The program updates the total steps and tracks successful days.
5. After the loop finishes, the program calculates the average and displays the weekly summary.

---

## What I Learned

### 1. Program Logic

Before writing code, I learned to break a problem into smaller steps:

- **Input:** What data does the program need?
- **Process:** What operations should the program perform?
- **Output:** What results should the program display?
- **Variables:** What values need to be stored or updated?

**Key lesson:** Understanding the problem and planning the logic before writing code makes programming easier.

### 2. For Loops and Iterations

A `for` loop repeats a block of code.

```python
for i in range(1, 8):
    print(i)
```

- `for` controls the repetition.
- `range(1, 8)` provides numbers from 1 to 7.
- `i` receives a new value during each iteration.
- An iteration is one execution of the loop body.

**Key lesson:** The `for` loop controls repetition, not the variable `i`.

### 3. Loop Variables

A loop variable holds the current value during an iteration.

```python
for day in range(1, 8):
    print(day)
```

- First iteration: `day = 1`
- Second iteration: `day = 2`
- Third iteration: `day = 3`

The variable name does not have to be `i`. It can be `day`, `number`, or another meaningful name.

**Key lesson:** A loop variable does not store all previous values. Its value is replaced during each iteration.

### 4. The Range Function

The `range()` function produces a sequence of numbers.

```python
range(start, stop, step)
```

- `start`: The first value, which is included.
- `stop`: The stopping point, which is excluded.
- `step`: The difference between consecutive values.

Example:

```python
range(1, 8)
```

Produces: `1, 2, 3, 4, 5, 6, 7`.

Another example:

```python
range(2, 8, 2)
```

Produces: `2, 4, 6`.

**Key lesson:** The stop value is excluded, and the step determines how the values change.

### 5. Variable Reassignment

Variable reassignment means updating an existing variable.

```python
total = 0
total = total + 100
```

Python evaluates the expression on the right side first and then assigns the result to the variable on the left.

The `=` operator represents assignment, not mathematical equality.

**Key lesson:** I can update a variable using its previous value.

### 6. Accumulators

An accumulator collects values across multiple iterations.

```python
total = 0

for i in range(1, 4):
    total = total + i
```

How the value changes:

- Initial value: `total = 0`
- First iteration: `0 + 1 = 1`
- Second iteration: `1 + 2 = 3`
- Third iteration: `3 + 3 = 6`

**Key lesson:** The accumulator stores the running total, while the loop variable receives the current value from `range()`.

### 7. Variable Initialization

Some variables need an initial value before a loop starts.

```python
total = 0
```

Initializing the variable before the loop allows it to keep its updated value across iterations.

If I reset it inside the loop, the previous accumulated value will be lost.

**Key lesson:** Initialization and updating are different operations.

### 8. If Statements Inside Loops

An `if` statement can be placed inside a loop.

```python
if daily_steps >= steps:
    print("Goal achieved")
```

The condition is checked during each iteration.

- `True`: The code inside the `if` block executes.
- `False`: The code inside the `if` block is skipped.

**Key lesson:** An `if` statement does not always need a `print()` statement. It can also perform calculations or update variables without displaying anything.

### 9. Input vs Output

The `input()` function collects information from the user.

The `print()` function displays information.

I learned that calculations can happen inside a loop while the final results are displayed outside it.

A `print()` statement can also be placed inside a loop when I want to display something during each iteration.

**Key lesson:** The placement of `print()` determines when the output appears.

### 10. F-Strings and Dynamic Output

F-strings allow me to insert variable values into strings.

```python
print(f"Goal achieved on Day {i}")
```

The value of `i` changes during each iteration, so the displayed day number changes automatically.

**Key lesson:** F-strings make output dynamic and easier to read.

### 11. Hardcoding

Hardcoding means using fixed values directly in code when a dynamic value would be more appropriate.

Example:

```python
print("Goal achieved on Day 4")
```

This always displays Day 4.

A more flexible approach is:

```python
print(f"Goal achieved on Day {i}")
```

**Key lesson:** Using variables instead of unnecessary fixed values makes code more flexible and reusable.

### 12. Average Calculation

To calculate the average number of steps:

```python
average = total / 7
```

The average is calculated by dividing the total steps by the number of days.

I also learned about the `round()` function, which rounds numbers to a specified number of decimal places.

```python
round(15.6789, 2)
```

Result: `15.68`.