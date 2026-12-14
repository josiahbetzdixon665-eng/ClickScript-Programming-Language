# ClickScript Changelog

© 2026 josiahbetzdixon665-eng. All Rights Reserved.

---

## v1 *(December 9, 2026)*

### What's New
* **Added `let` (Variables):** Assigns an **ID** (variable name) to any non-negative integer.
* **Added `write` (Output):** Outputs the value of any **known** variable to the **terminal**.

### Example Code
```text
Line 1: let number = 1;
Line 2: write number;
```
### Expected Output
```text
1
```

> **Note:** This is an early release of ClickScript. Version 1 only supports integer variable assignment and variable output.

## v2 *(December 11, 2026)*

### What's New
* **Added `cls` (Command):** Clears screen. Needs a semicolon at the end to function.
* **Added `check` (Output):** Checks to make sure a conditional is **True** or **False**.
* **Added conditional statements:** `!=`, `==`, `>`, `>=`, `<`, `<=`.
* **Added arithmetic:** Handles math using PEMDAS, can also handle parentheses.
* **Added Boolean:** **True** and **False**.
* **`let` now supports negative numbers both as answers to expressions and numbers in the expressions.** 

### Example Code
```text
> let x = 1;
> let y = 2;
> let z = y > x;
> check z;
True
> write x;
1
> let s = 3 + x;
> let a = s > x;
> check z == a;
True
> let b = 5 * 4 * (5 / 3) + 4 - 5;
> write b;
32.333333333333336
> cls;
```
(32.333333333333336 is the exact number the computer gives)

### Expected Output
```text
ClickScript Version 2 (Type 'exit' to quit)
> 
```

## v3 *(December 13, 2026)*

### What's New
* **Added `if` `else` (Control Flow):** Controls the flow of the code.
* **Upgraded `write`:** `write` now not only prints variables that are integers, but also outputs strings and is able to allow variable assignment with `write x = 3;`.
* **Dynamic scope insight:** If you use nested if's, you gain more >'s to each line.

### Example Code

```text
> let x = 3;
> let y = 4;
> let z = y > x;
> if (z == True) {
>> if (x + y == 7) {
>>> write "3 + 4 = 7!";
>>> } else {
>>> write "I have nothing for you right now...";
>>> }
>> }
3 + 4 = 7!
>
```

## v4 *(December 14, 2026)*

### What's New
* **Added `while` loops:** Used to loop a program as long a set condition is met
* **Added `for` loops:** Used to loop a program an x amount of times

### Example Code

```text
> let x = 3;
> let y = 4;
> let z = y > x;
> if (z == True) {
>> for (4) {
>>> let num = 0;
>>> while (num <= 6) {
>>>> write num;
>>>> let num = num + 1;
>>>> }
>>> }
>> } else {
>> write "I have nothing for you right now...";
>> }
0
1
2
3
4
5
6
0
1
2
3
4
5
6
0
1
2
3
4
5
6
0
1
2
3
4
5
6
>
```
* The output of num at the end should be equal to 7.
