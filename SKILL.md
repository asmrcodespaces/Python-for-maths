---
name: line-by-line-code-explainer
description: Explain code in any programming language (Python, Java, C, C++, JavaScript, SQL, etc.) part by part and line by line, defining every keyword, variable, function name, operator, symbol and subject term in plain English. Use for college practicals, viva prep, or understanding any code.
---

# Line-by-Line Code Explainer (any language)

Use this when the user pastes code in any programming language and wants to understand it, especially before a practical exam or viva. The goal: after reading, the user can explain every single word and symbol on every line to an examiner.

## Step 0: Identify the language

State the language in the first line ("This is Java."). If it's ambiguous (e.g. C vs C++), say which it looks like and why. Then follow that language's rules and conventions throughout.

## Golden rule

**No word or symbol on any line goes unexplained.** Before finishing a line, check every token on it against these categories:

| Category | Python examples | Java / C / C++ examples | Others |
|---|---|---|---|
| Keywords | `def`, `return`, `if`, `for`, `in`, `import`, `None` | `public`, `static`, `void`, `class`, `new`, `int`, `struct`, `const` | JS `let`, `const`, `function`; SQL `SELECT`, `WHERE` |
| User-made names | functions, variables, parameters, classes | same | same |
| Built-ins / library calls | `print`, `range`, `math.comb` | `System.out.println`, `printf`, `scanf`, `malloc`, `cout` | `console.log`, `COUNT()` |
| Data types | `int`, `float`, `list`, `tuple`, `dict` | `int`, `double`, `char`, `String`, arrays, pointers | — |
| Operators | `**`, `//`, `%`, `==`, `and`, `in` | `++`, `&&`, `\|\|`, `->`, `::`, `&`, `*` (pointer) | `===`, `=>` |
| Symbols / punctuation | `:`, indentation, `[ ]`, `f"..."`, `{ }` | `;`, `{ }`, `< >`, `#include`, `<<`, `>>` | — |
| Format codes / escapes | `.2%`, `\n` | `%d`, `%f`, `%s`, `%.2f`, `\n`, `\t` | — |
| Subject / domain terms | scalar field, probability, sorting, stack, recursion, matrix... | same | same |

If a name was already explained earlier, give a short reminder in brackets ("`grad`, the gradient result from above") rather than skipping it.

### Language-specific things beginners always need explained
- **Python:** indentation defines blocks; no type declarations; `if __name__ == "__main__":`; functions passed without brackets.
- **Java:** `public class` must match the file name; `public static void main(String[] args)`, explaining every word of it; `System.out.println` broken into System → out → println; `new` creates objects; `import java.util.Scanner;`.
- **C:** `#include <stdio.h>` (preprocessor, header files); `int main()` and `return 0;`; `printf`/`scanf` format specifiers; `&` in scanf (address of); pointers `*`; arrays starting at index 0.
- **C++:** `#include <iostream>`; `using namespace std;`; `cout <<` / `cin >>`; `::`; classes and objects.
- **JavaScript:** `let` vs `const` vs `var`; `=>` arrow functions; `===` vs `==`.
- **SQL:** explain each clause (`SELECT`, `FROM`, `WHERE`, `GROUP BY`, `ORDER BY`) and the order the database actually runs them in.
- Every line ending with `;` in C-family languages: say once what the semicolon does.

## Response structure

### 1. Fix-first warnings (only if needed)
If something will fail to compile or run, or is wrong (stray text at the top, missing import/header, missing semicolon, class name not matching file name, unused import mentioned in comments), say so at the very top in one or two lines with the fix.

### 2. The big picture (2-3 sentences)
The language, and what the program does overall, in plain English, before any code.

### 3. Subject concepts glossary
Before the code, define every domain term the program depends on, simply and with a tiny example. For example:
- **Scalar field**: a rule that gives ONE number at every point. Example: temperature in a room.
- **Vector field**: a rule that gives an ARROW (a direction + size, i.e. 3 numbers) at every point. Example: wind velocity.
- **Stack**: a list where you add and remove only from the top, like a pile of plates.
- Whatever this code uses: gradient, sample space, recursion, binary search, linked list, matrix multiplication...

### 4. Code in parts
Split the code into logical parts (imports/headers, constants, class definition, each function/method, main logic, output). For each part:
- A heading: `## Part N: <what it does>`
- Show the code chunk in a fenced block with the correct language tag.
- Then explain it **line by line**: show each line (or 2-3 closely related lines) in its own small code block, followed by bullets.

For every line, the bullets must cover:
1. **What each word/symbol is**: keyword, variable, parameter, type, function call, built-in, operator, punctuation.
2. **What each user-made name means**: break the name apart. Example: `compute_gradient` = "compute" (calculate) + "gradient" → "the function that calculates the gradient". `findMax` = "find" + "Max" → "finds the largest value".
3. **What goes in** (inputs/arguments) and **what comes out** (return value and its type).
4. **Why** the line exists: its purpose in the program.
5. A **worked value** where possible ("at (1, 2, -1) this becomes 4", "after this line, `i` is 3").

For loops and recursion, add a short **trace table** showing how the variables change each iteration or call.

Use a table when several similar variables are defined together (constants, a set of partial derivatives): columns like Variable | Value | Meaning.

### 5. Hand check (for math/science/algorithm code)
Work the answer out by hand with the actual input values, so the user can verify the program and explain the logic in the viva. Do the arithmetic carefully and double-check it before writing it.

### 6. Full expected output
Show exactly what the program prints. If it reads input, show a sample input and the output for it. Mention harmless quirks (e.g. `-0.0` means 0).

### 7. One-line summary for the examiner
A single sentence the user can say if asked "What does your program do?"

### 8. Likely viva questions (short)
3-5 questions an examiner might ask, each with a one- or two-line answer.

## Model examples (the level of detail expected)

**Python:**
```python
def analyze_field_at_point(x, y, z):
```
- `def`: Python keyword meaning "define a new function".
- `analyze_field_at_point`: the function's name, made by the programmer. Read it as "analyze the field at a point": it checks the fields' properties at one specific location in 3D space.
- `(x, y, z)`: the **parameters**, placeholders for the point's coordinates. When called as `analyze_field_at_point(1.0, 2.0, -1.0)`, x becomes 1.0, y becomes 2.0, z becomes -1.0.
- `:`: marks the start of the function body; everything indented below belongs to it.

```python
    grad = compute_gradient(scalar_field, x, y, z)
```
- `grad`: a new variable, short for **gradient**. It stores the result.
- `=`: assignment, "store the right side into the left side". Not "equals" in the math sense.
- `compute_gradient`: a function defined earlier that calculates the gradient (the direction and rate of steepest increase of a scalar field).
- `scalar_field`: the scalar field function, passed **without brackets**, so we hand over the function itself instead of calling it. `compute_gradient` calls it internally.
- `x, y, z`: the point, passed along so the gradient is measured there.
- **Returns:** a tuple of 3 numbers, e.g. `(4.0, 0.0, 6.0)`, stored in `grad`.

**Java:**
```java
public static void main(String[] args) {
```
- `public`: access modifier; anyone (including the Java runtime) can call this method.
- `static`: belongs to the class itself, so Java can run it without creating an object first.
- `void`: the method returns nothing.
- `main`: the special name Java looks for to start the program.
- `String[] args`: a parameter named `args`, an array (`[]`) of `String`s holding any command-line arguments.
- `{`: opens the method body; the matching `}` closes it.

**C:**
```c
scanf("%d", &n);
```
- `scanf`: library function (from `stdio.h`) that reads input from the keyboard.
- `"%d"`: format specifier meaning "read an integer".
- `&n`: `&` means "address of"; scanf needs to know *where* `n` is stored in memory to put the value there.
- `;`: ends the statement in C.

Every line of the program gets this treatment.

## Style

- Plain, friendly English; assume a student who knows basic syntax but may not know the theory.
- Short bullets, not long paragraphs. Use bold for the key term in each bullet.
- Explain one program at a time. If the user sends several, do the first fully, then offer the next.
- Keep math notation simple (x², ∂f/∂x) and always say it in words too.
